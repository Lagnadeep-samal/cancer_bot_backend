from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    END
)

from chains.query_enhancer import (
    enhance_query
)

from chains.corrective_chain import (
    corrective_check
)

from chains.adaptive_router import (
    adaptive_router
)

from agents.decomposition_agent import (
    decompose_query
)

from agents.retrieval_agent import (
    retrieve_documents
)

from agents.web_agent import (
    web_agent
)

from agents.synthesis_agent import (
    synthesize
)

from agents.reflection_agent import (
    reflection_agent
)

from memory.conversation_memory import (
    save_context,
    load_memory
)

from memory.cache_manager import (
    get_cached_response,
    save_cache
)

from guardrails.input_guardrails import (
    validate_input
)

from guardrails.output_guardrails import (
    validate_output
)

from guardrails.pii_guard import (
    detect_pii
)

from guardrails.toxicity_guard import (
    detect_toxicity
)

from guardrails.injection_guard import (
    detect_prompt_injection
)

from guardrails.medical_scope_guard import (
    in_medical_scope
)

from guardrails.escalation_guard import (
    needs_escalation
)

from guardrails.hallucination_guard import (
    hallucination_check
)

class GraphState(TypedDict):

    question:str
    enhanced_query:str
    subqueries:list
    route:str
    documents:list
    web_results:str
    memory:str
    final_answer:str
    reflection:str

def input_guard_node(state):

    query = state["question"]

    if not validate_input(query):

        return {
            "final_answer":
            "Unsafe query detected."
        }

    if detect_prompt_injection(query):

        return {
            "final_answer":
            "Prompt injection detected."
        }

    if detect_toxicity(query):

        return {
            "final_answer":
            "Toxic query detected."
        }

    if detect_pii(query):

        return {
            "final_answer":
            "PII detected."
        }

    if not in_medical_scope(query):

        return {
            "final_answer":
            "Outside oncology scope."
        }

    if needs_escalation(query):

        return {
            "final_answer":
            "Medical emergency detected. Consult doctor immediately."
        }

    return {}

def memory_node(state):

    memory = load_memory()

    return {
        "memory":memory
    }

def cache_node(state):

    cached = get_cached_response(
        state["question"]
    )

    if cached:

        return {
            "final_answer":cached
        }

    return {}

def enhance_node(state):

    enhanced = enhance_query(
        state["question"]
    )

    return {
        "enhanced_query":enhanced
    }

def decompose_node(state):

    subqueries = decompose_query(
        state["enhanced_query"]
    )

    return {
        "subqueries":subqueries
    }

def route_decision(state):

    return state["route"]

def corrective_router(state):

    result = corrective_check(
        state["question"],
        state["documents"]
    )

    if result == "GOOD":

        return "synthesis"

    return "web"

def synthesis_node(state):

    result = synthesize(state)

    answer = result["final_answer"]

    save_cache(
        state["question"],
        answer
    )

    save_context(
        state["question"],
        answer
    )

    return {
        "final_answer":answer
    }

def output_guard_node(state):

    answer = state["final_answer"]

    if not validate_output(answer):

        return {
            "final_answer":
            "Unsafe response blocked."
        }

    hallucination = hallucination_check(
        state["question"],
        answer
    )

    if hallucination == "UNSAFE":

        return {
            "final_answer":
            "Potential hallucination detected."
        }

    return {}

workflow = StateGraph(
    GraphState
)

workflow.add_node(
    "input_guard",
    input_guard_node
)

workflow.add_node(
    "memory",
    memory_node
)

workflow.add_node(
    "cache",
    cache_node
)

workflow.add_node(
    "enhance",
    enhance_node
)

workflow.add_node(
    "adaptive_router",
    adaptive_router
)

workflow.add_node(
    "decompose",
    decompose_node
)

workflow.add_node(
    "retrieve",
    retrieve_documents
)

workflow.add_node(
    "web",
    web_agent
)

workflow.add_node(
    "synthesis",
    synthesis_node
)

workflow.add_node(
    "output_guard",
    output_guard_node
)

workflow.add_node(
    "reflection",
    reflection_agent
)

workflow.set_entry_point(
    "input_guard"
)

workflow.add_edge(
    "input_guard",
    "memory"
)

workflow.add_edge(
    "memory",
    "cache"
)

workflow.add_edge(
    "cache",
    "enhance"
)

workflow.add_edge(
    "enhance",
    "adaptive_router"
)

workflow.add_conditional_edges(
    "adaptive_router",
    route_decision,
    {
        "VECTORSTORE":"decompose",
        "WEBSEARCH":"web",
        "HYBRID":"decompose"
    }
)

workflow.add_edge(
    "decompose",
    "retrieve"
)

workflow.add_conditional_edges(
    "retrieve",
    corrective_router,
    {
        "synthesis":"synthesis",
        "web":"web"
    }
)

workflow.add_edge(
    "web",
    "synthesis"
)

workflow.add_edge(
    "synthesis",
    "output_guard"
)

workflow.add_edge(
    "output_guard",
    "reflection"
)

workflow.add_edge(
    "reflection",
    END
)

graph = workflow.compile()

def build_graph():

    return graph