"""Minimal formal witnesses, not historical simulations or empirical validation."""
from fm01_02 import *
from fm03 import apply
from fm04 import Rule,alternatives
from dataclasses import replace
from pathlib import Path
import json

passed=[]
def check(name,condition):
    if not condition: raise AssertionError(name)
    passed.append(name)

def E(i,u,v,l,k,stage='enabled',use=Y): return Edge(i,u,v,frozenset({l}),k,stage,use)

def rejects(fn):
    try: fn()
    except ValueError: return True
    return False

# Abstract access system: arbitrary node classes; two AND/OR paths.
z=validate(State('abstract scope A',tuple(Node(i,k) for i,k in [('p','person'),('a','association'),('b','council'),('r','resource')]),(E('a1','p','a','L04','authorization'),E('a2','a','r','L03','access'),E('b1','p','b','L05','membership','enabled',N),E('b2','b','r','L03','access','enabled',N)),(Function('f','defined access', (Plan(frozenset({'a1','a2'})),Plan(frozenset({'b1','b2'}))),True),)))
check('01 heterogeneous graph without production/AI',feasibility(z,'f')==Y)
check('02 alternative path',dependence(z,'f',{'a1'})=='alternativa_factible')
check('03 joint necessary, nonadditive qualitative',dependence(z,'f',{'a1','b1'})=='necesaria_para_objetivo')
u=replace(z,functions=(replace(z.functions[0],complete=False),))
check('04 incomplete alternatives are unknown',dependence(u,'f',{'a1','b1'})=='indeterminada')
check('05 invalid active/availability rejected',rejects(lambda:apply(z,'create',E('bad','p','a','L04','bad','registered',Y))))
# OP01..08 on a second, dissimilar knowledge system, no fixed node/edge names.
b=validate(State('abstract scope B',(Node('teacher','person'),Node('learner','person'),Node('archive','institution')),(E('instruction','teacher','learner','L01','teach'),),(Function('learn','defined learning task',(Plan(frozenset({'instruction'})),),True),)))
b1=apply(b,'create',E('document','archive','learner','L01','resource','registered',N))
b2=apply(b1,'enable','document')
b3=apply(b2,'function',Function('learn','defined learning task',(Plan(frozenset({'instruction'})),Plan(frozenset({'document'}),frozenset({'accessible'}))),True))
check('06 unknown condition is not availability',dependence(b3,'learn',{'instruction'})=='indeterminada')
check('07 transfer without feasible destination rejected',rejects(lambda:apply(b3,'transfer','learn','instruction','document')))
b4=apply(b3,'fact','accessible',Y)
b5=apply(b4,'transfer','learn','instruction','document')
check('08 pure reassignment preserves feasible dependence',dependence(b4,'learn',{'instruction'})==dependence(b5,'learn',{'instruction'})=='alternativa_factible' and feasibility(b5,'learn',actual=True)==Y)
b6=apply(b5,'modify','document',(('format','accessible version'),))
b7=apply(b6,'suspend','document'); b8=apply(b7,'reactivate','document'); b9=apply(b8,'activate','document',Y)
b10=apply(apply(b9,'suspend','document'),'retire','document')
check('09 lifecycle OP01-08 and historical identity',b10.edge('document').stage=='retired' and b9.edge('document').use==Y and b10.t==b.t and b10.memory==b.memory)
check('10 retired relation cannot reactivate',rejects(lambda:apply(b10,'reactivate','document')))
# Third system: structural perturbation, cross-layer conditional alternatives.
c=apply(z,'node_create',Node('route','infrastructure'))
c=apply(c,'create',E('link','route','r','L06','connection','registered',N))
c=apply(c,'enable','link')
shock=apply(c,'node_retire','a')
check('11 node removal retires incident relations only',shock.edge('a1').stage==shock.edge('a2').stage=='retired' and shock.edge('b1').stage=='enabled')
guard=lambda s,i: Y if s.edge('a1').stage=='retired' else N
rules=(Rule('access_via_b',guard,(('activate','b1',Y),('activate','b2',Y),('memory',Memory('loss','loss of authorization',Y)))),Rule('loss_without_recovery',guard,(('node_retire','b'),)),Rule('unresolved',lambda s,i:U,()),Rule('invalid',guard,(('activate','a1',Y),)))
branches,unknown,invalid=alternatives(shock,rules)
check('12 same state permits distinct conditional branches',set(branches)=={'access_via_b','loss_without_recovery'} and unknown==('unresolved',) and len(invalid)==1)
check('13 no mandatory recovery',feasibility(branches['access_via_b'],'f',actual=True)==Y and feasibility(branches['loss_without_recovery'],'f')==N)
check('14 one tick per transition not per operator; explicit memory',all(s.t==shock.t+1 for s in branches.values()) and len(branches['access_via_b'].memory)==1 and shock.memory==())
check('15 no rules means unresolved not default evolution',alternatives(shock,())==({},(),()))
check('16 original states immutable',z.edge('a1').stage=='enabled' and z.t==0 and b.edge('instruction').use==Y)
# Optional layer membership, unknown facts and collapse are allowed by the base.
d=apply(c,'create',Edge('craft','p','r',frozenset({'L01','L02'}),'skill exchange','unknown',U))
check('17 all six layers allowed without requiring all in every case',set().union(*(e.layers for e in d.edges))==LAYERS and b.edges[0].layers==frozenset({'L01'}))
d=apply(d,'function',Function('craft_goal','specified craft',(Plan(frozenset({'craft'})),),True))
check('18 unknown baseline never yields a dependence verdict',dependence(d,'craft_goal',{'craft'})=='base_indeterminada')
empty=State('abstract scope C',())
check('19 empty graph valid as formal collapse boundary',validate(empty)==empty)
check('20 no implicit memory decay',alternatives(branches['access_via_b'],(Rule('identity',lambda s,i:Y,()),))[0]['identity'].memory==branches['access_via_b'].memory)
result={'scope':'formal witnesses only; no historical data; no FM05','status':'PASS_LOCAL' ,'checks':passed,'branches':{k:{'time':s.t,'target_feasibility':feasibility(s,'f').value,'realization':feasibility(s,'f',actual=True).value} for k,s in branches.items()},'unresolved':unknown,'rejected':invalid}
Path(__file__).with_name('resultados.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'PASS_LOCAL {len(passed)}/{len(passed)}')
for x in passed: print(x)
