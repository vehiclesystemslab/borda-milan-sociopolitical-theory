"""FM-04: conditional transition hypotheses; no universal outcome selector.
A rule's guard and effects are model inputs requiring independent justification.
Each rule is one alternative (not automatically a joint application of all rules).
"""
from dataclasses import dataclass,replace
from fm03 import apply
from fm01_02 import validate,Truth,Y,N,U

@dataclass(frozen=True)
class Rule:
    id:str
    guard:object  # pure function State, Inputs -> Truth
    effects:tuple  # explicit operator calls, evaluated sequentially within one step


def alternatives(z,rules,inputs=None):
    validate(z); candidates={}; unresolved=[]; rejected=[]
    if len({r.id for r in rules})!=len(rules): raise ValueError('duplicate rule')
    for r in rules:
        status=r.guard(z,inputs)
        if not isinstance(status,Truth): raise ValueError('guard must return Truth')
        if status==U: unresolved.append(r.id); continue
        if status==N: continue
        try:
            candidate=z
            for op in r.effects: candidate=apply(candidate,*op)
            candidates[r.id]=validate(replace(candidate,t=z.t+1))
        except ValueError as exc: rejected.append((r.id,str(exc)))
    # No candidate is NOT proof of no change. No exhaustive-branches claim.
    return candidates,tuple(unresolved),tuple(rejected)
