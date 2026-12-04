"""FM-01/02 qualitative projection: independent of operators and dynamics.
No empirical inference, numeric capacities, or predefined actors.
"""
from dataclasses import dataclass
from enum import Enum

class Truth(str, Enum):
    YES='documentado_en_el_modelo'
    NO='excluido_en_el_modelo'
    UNKNOWN='indeterminado'
Y,N,U=Truth.YES,Truth.NO,Truth.UNKNOWN
LAYERS=frozenset(f'L{i:02d}' for i in range(1,7))

def require(ok, msg):
    if not ok: raise ValueError(msg)

def conjunction(values):
    values=tuple(values)
    return N if N in values else U if U in values else Y

@dataclass(frozen=True)
class Node:
    id:str
    kind:str
    present:bool=True

@dataclass(frozen=True)
class Edge:
    id:str
    src:str
    dst:str
    layers:frozenset
    kind:str
    stage:str='registered'  # registered / enabled / suspended / retired / unknown
    use:Truth=U
    directed:bool=True
    properties:tuple=()
    @property
    def available(self):
        return Y if self.stage=='enabled' else U if self.stage=='unknown' else N

@dataclass(frozen=True)
class Plan:
    edges:frozenset
    conditions:frozenset=frozenset()
    # Explicit qualitative witness: all prerequisites are required together.

@dataclass(frozen=True)
class Function:
    id:str
    target:str
    plans:tuple
    complete:bool=False  # completeness is a declared assumption, not inferred

@dataclass(frozen=True)
class Memory:
    id:str
    mechanism:str
    evidence:Truth

@dataclass(frozen=True)
class State:
    scope:str
    nodes:tuple
    edges:tuple=()
    functions:tuple=()
    facts:tuple=()
    memory:tuple=()
    t:int=0  # logical observation steps, not calendar years

    def edge(self,key):
        found=[e for e in self.edges if e.id==key]
        require(len(found)==1,'unknown edge '+key)
        return found[0]
    def function(self,key):
        found=[f for f in self.functions if f.id==key]
        require(len(found)==1,'unknown function '+key)
        return found[0]


def validate(z):
    require(bool(z.scope) and type(z.t) is int and z.t>=0,'invalid scope/time')
    for items in (z.nodes,z.edges,z.functions,z.memory):
        require(all(x.id for x in items) and len({x.id for x in items})==len(items),'invalid/duplicate identity')
    nodes={n.id:n for n in z.nodes}
    require(all(n.kind for n in z.nodes),'missing node type')
    require(len(dict(z.facts))==len(z.facts) and all(k and isinstance(v,Truth) for k,v in z.facts),'invalid facts')
    for e in z.edges:
        require(e.src in nodes and e.dst in nodes and e.kind and e.layers and e.layers<=LAYERS,'invalid typed relation')
        require(e.stage in {'registered','enabled','suspended','retired','unknown'} and isinstance(e.use,Truth),'invalid lifecycle')
        require(e.stage=='retired' or (nodes[e.src].present and nodes[e.dst].present),'relation to retired node')
        require(e.use!=Y or e.available==Y,'active relation must be feasible')
        require(e.available!=N or e.use==N,'unavailable relation cannot be used')
        require(len(dict(e.properties))==len(e.properties),'duplicate property')
    ids={e.id for e in z.edges}
    for f in z.functions:
        require(bool(f.target) and all(p.edges<=ids for p in f.plans),'undefined target or plan relation')
    require(all(m.mechanism and isinstance(m.evidence,Truth) for m in z.memory),'invalid memory')
    return z


def feasibility(z,fid,removed=frozenset(),actual=False):
    """OR over declared alternatives, AND within each plan; unknown is not false.
    Pure removal adds a restriction only; no compensation or new alternatives.
    Qualitative target: not a measure of quantity or welfare.
    """
    validate(z); f=z.function(fid); facts=dict(z.facts)
    require(set(removed)<={e.id for e in z.edges},'unknown removed edge')
    values=[]
    for p in f.plans:
        if p.edges & set(removed): values.append(N); continue
        values.append(conjunction([z.edge(e).use if actual else z.edge(e).available for e in p.edges]+[facts.get(c,U) for c in p.conditions]))
    if Y in values: return Y
    if f.complete and U not in values: return N
    return U


def dependence(z,fid,removed):
    baseline=feasibility(z,fid)
    if baseline!=Y: return 'base_indeterminada' if baseline==U else 'objetivo_inviable'
    counter=feasibility(z,fid,removed)
    return {Y:'alternativa_factible',N:'necesaria_para_objetivo',U:'indeterminada'}[counter]
