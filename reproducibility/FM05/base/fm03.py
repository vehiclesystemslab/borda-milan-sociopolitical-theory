"""FM-03 extension over FM-01/02. Pure atomic operators, no automatic time or memory."""
from dataclasses import replace
from fm01_02 import *

def put(z,e):
    return replace(z,edges=tuple(e if old.id==e.id else old for old in z.edges))

def apply(z,op,*a):
    validate(z)
    if op=='node_create':
        n,=a; out=replace(z,nodes=z.nodes+(n,))
    elif op=='node_retire':
        key,=a; require(any(n.id==key and n.present for n in z.nodes),'unknown/retired node')
        out=replace(z,nodes=tuple(replace(n,present=False) if n.id==key else n for n in z.nodes),edges=tuple(replace(e,stage='retired',use=N) if key in (e.src,e.dst) else e for e in z.edges))
    elif op=='create':
        e,=a; require(e.stage in ('registered','unknown'),'creation is not activation')
        out=replace(z,edges=z.edges+(e,))
    elif op=='fact':
        k,v=a; d=dict(z.facts); d[k]=v; out=replace(z,facts=tuple(sorted(d.items())))
    elif op=='function':
        f,=a; out=replace(z,functions=tuple(x for x in z.functions if x.id!=f.id)+(f,))
    elif op=='memory':
        m,=a; out=replace(z,memory=tuple(x for x in z.memory if x.id!=m.id)+(m,))
    elif op=='transfer':
        fid,i,j=a; e=z.edge(i); f=z.edge(j); target=z.function(fid)
        require(i!=j and e.use==Y and f.available==Y,'invalid reassignment')
        def witness(state,edge):
            facts=dict(state.facts)
            return any(edge in p.edges and conjunction([state.edge(k).use for k in p.edges]+[facts.get(c,U) for c in p.conditions])==Y for p in target.plans)
        require(witness(z,i),'origin not a realized plan of this target')
        out=put(put(z,replace(e,use=N)),replace(f,use=Y))
        require(witness(out,j),'destination not a realized alternative of this target')
    else:
        key,*args=a; e=z.edge(key); require(e.stage!='retired','retired relation immutable')
        if op=='enable':
            require(e.stage=='registered','not first enable'); new=replace(e,stage='enabled',use=N)
        elif op=='activate':
            require(e.available==Y and args[0] in (Y,N),'activation requires known availability'); new=replace(e,use=args[0])
        elif op=='modify':  # OP04: type-specific qualitative change; no universal order
            new=replace(e,properties=tuple(args[0]))
        elif op=='suspend':
            require(e.stage=='enabled','not enabled'); new=replace(e,stage='suspended',use=N)
        elif op=='retire':
            require(e.stage in ('registered','suspended'),'suspend first'); new=replace(e,stage='retired',use=N)
        elif op=='reactivate':
            require(e.stage=='suspended','not suspended'); new=replace(e,stage='enabled',use=N)
        else: raise ValueError('unknown operator '+op)
        out=put(z,new)
    return validate(out)
