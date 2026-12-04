"""FM-05 qualitative analysis of declared FM-04 transitions.
No transition rules, recovery objective, time unit, or history data imposed.
For finite stationary examples only: state equality is model equality,
not proof of historical identity. Closed SCCs require declared completeness.
"""
from collections import deque
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / 'base'))
from fm01_02 import validate, feasibility, dependence, Y, N, U
from fm04 import alternatives


def signature(z):
    """Exact finite state description modulo observation index and list order.
    Retired identities and explicit memory remain in the description.
    Guard/effects must be stationary and respect this equivalence.
    """
    validate(z)
    byid = lambda xs: tuple(sorted(xs, key=lambda x: x.id))
    return (z.scope, byid(z.nodes), byid(z.edges), byid(z.functions),
            tuple(sorted(z.facts)), byid(z.memory))


def profile(z, fid, groups):
    """Qualitative feasibility and actual use, not population or intensity."""
    return {'feasibility': feasibility(z, fid).value,
            'realization': feasibility(z, fid, actual=True).value,
            'dependence': {k:dependence(z, fid, v) for k,v in groups.items()}}


def trace_graph(initial, rules, inputs=None, *, complete=False, stationary=False, limit=100):
    """Explore a finite declared model, with explicit completeness assumptions.
    No successor is not silently replaced with a self-loop. Unresolved/rejected
    or truncated exploration blocks closure/attraction claims. Rules must not
    depend on t (or order ignored by signature) in the stationary case.
    """
    if not stationary:
        raise ValueError('time-invariant quotient requires explicit stationarity')
    states=[validate(initial)]; index={signature(initial):0}; edges={}; gaps=[]
    q=deque([0])
    while q:
        i=q.popleft(); edges[i]=set()
        cand,unknown,rejected=alternatives(states[i],rules,inputs)
        if unknown or rejected: gaps.append((i,'unresolved_or_rejected',list(unknown),list(rejected)))
        if not cand: gaps.append((i,'no_declared_successor'))
        for name,s in cand.items():
            k=signature(s)
            if k not in index:
                if len(states)>=limit:
                    gaps.append((i,'exploration_limit',name)); continue
                index[k]=len(states); states.append(s); q.append(index[k])
            edges[i].add(index[k])
    # Completeness is a hypothesis of the example, not a computed historical fact.
    certified=bool(complete and not gaps)
    return states,edges,gaps,certified


def reachable(adj,i):
    seen={i}; q=[i]
    while q:
        for j in adj[q.pop()]:
            if j not in seen: seen.add(j); q.append(j)
    return seen


def closed_components(adj, certified):
    """Terminal strongly connected components of a certified finite model."""
    if not certified: return None
    reaches={i:reachable(adj,i) for i in adj}; remaining=set(adj); out=[]
    while remaining:
        i=min(remaining); c={j for j in reaches[i] if i in reaches[j]}
        remaining-=c
        if all(adj[j] and adj[j]<=c for j in c): out.append(c)
    return out


def basins(adj,target,certified):
    """Possible entry vs inevitable finite-time entry along EVERY path.
    No fairness assumption. Target must be closed for persistent membership.
    """
    if not certified: return None
    target=set(target)
    if not target or not target<=set(adj) or not all(adj[i] and adj[i]<=target for i in target):
        raise ValueError('target must be nonempty and closed')
    possible={i for i in adj if reachable(adj,i)&target}
    necessary=set(target)
    while True:
        new=necessary|{i for i in adj if adj[i] and adj[i]<=necessary}
        if new==necessary: break
        necessary=new
    return {'possible':possible,'inevitable':necessary}
