from typing import TypedDict, List, Dict, Any, Annotated
from langgraph.graph import StateGraph, END
from .agents import AuditorAgent, ScoutAgent, FeatureAgent
from .ml.matcher import PartnerMatcher

# Define State
class AgentState(TypedDict):
    input_text: str
    project_topic: str
    ad8_evidence: List[Dict[str, str]]
    scout_report: Dict[str, Any]
    features: Dict[str, Any]
    match_score: float

# Initialize Agents & Models
auditor = AuditorAgent()
scout = ScoutAgent()
extractor = FeatureAgent()
matcher = PartnerMatcher()

# Pre-train matcher with dummy data if needed (for demo)
matcher.train(
    [{"budget": 50000, "staff_count": 5, "scope_alignment_score": 80},
     {"budget": 100000, "staff_count": 10, "scope_alignment_score": 90}],
    [75.0, 95.0]
)

# Nodes
def auditor_node(state: AgentState) -> Dict[str, Any]:
    print("--- Auditor Node ---")
    evidence = auditor.analyze_text(state["input_text"])
    return {"ad8_evidence": evidence}

def scout_node(state: AgentState) -> Dict[str, Any]:
    print("--- Scout Node ---")
    topic = state.get("project_topic", "General Policy")
    report = scout.run_mission(topic)
    return {"scout_report": report}

def extractor_node(state: AgentState) -> Dict[str, Any]:
    print("--- Extractor Node ---")
    features = extractor.extract_features(state["input_text"])
    return {"features": features}

def matcher_node(state: AgentState) -> Dict[str, Any]:
    print("--- Matcher Node ---")
    features = state.get("features", {})
    try:
        score = matcher.predict(features)
    except:
        score = 0.0
    return {"match_score": score}

# Build Graph
flow = StateGraph(AgentState)

flow.add_node("auditor", auditor_node)
flow.add_node("scout", scout_node)
flow.add_node("extractor", extractor_node)
flow.add_node("matcher", matcher_node)

# Flow: Start -> Auditor & Scout & Extractor (Parallel) -> Matcher -> End
# Note: LangGraph parallel execution is handled by edges from start
flow.set_entry_point("auditor")

flow.add_edge("auditor", "scout")
flow.add_edge("scout", "extractor")
flow.add_edge("extractor", "matcher")
flow.add_edge("matcher", END)

# Compile
app_graph = flow.compile()
