from langgraph.graph import END, START, StateGraph

from app.agent.nodes import AgentNodes
from app.agent.router import (
    route_after_context,
    route_after_llm,
    route_after_tools,
)
from app.agent.state import AgentState


def build_agent_graph(nodes: AgentNodes):

    graph = StateGraph(AgentState)

    graph.add_node(
        "initialize",
        nodes.initialize,
    )

    graph.add_node(
        "context",
        nodes.load_context,
    )

    graph.add_node(
        "llm",
        nodes.invoke_llm,
    )

    graph.add_node(
        "tools",
        nodes.execute_tools,
    )

    graph.add_node(
        "finalize",
        nodes.finalize,
    )

    graph.add_edge(
        START,
        "initialize",
    )

    graph.add_edge(
        "initialize",
        "context",
    )

    graph.add_conditional_edges(
        "context",
        route_after_context,
        {
            "llm": "llm",
            "finalize": "finalize",
        },
    )

    graph.add_conditional_edges(
        "llm",
        route_after_llm,
        {
            "tools": "tools",
            "finalize": "finalize",
        },
    )

    graph.add_conditional_edges(
        "tools",
        route_after_tools,
        {
            "llm": "llm",
            "finalize": "finalize",
        },
    )

    graph.add_edge(
        "finalize",
        END,
    )

    return graph.compile()
