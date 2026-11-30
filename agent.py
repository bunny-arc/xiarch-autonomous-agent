import time
from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from tools import ALL_TOOLS

SYSTEM_PROMPT = """You are an autonomous research and workspace execution agent.
You operate in a continuous Perceive -> Reason -> Act -> Observe loop until the user's goal is completely achieved.

Guidelines:
- Break complex goals into logical research and execution steps, keeping searches focused (1-2 targeted queries).
- If a web search returns insufficient results, autonomously refine your search query and try again.
- Save final deliverables (reports, summaries, comparisons) into clean Markdown or text files inside the workspace when requested or appropriate.
- Once all required actions are complete, provide a concise summary of what you accomplished."""


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def build_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash-lite-lite-lite-lite", temperature=0.2, max_retries=1)
    llm_with_tools = llm.bind_tools(ALL_TOOLS)

    def reasoner(state: AgentState):
        if len(state["messages"]) > 1:
            time.sleep(13)
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    graph = StateGraph(AgentState)
    graph.add_node("reasoner", reasoner)
    graph.add_node("tools", ToolNode(ALL_TOOLS))

    graph.add_edge(START, "reasoner")
    graph.add_conditional_edges("reasoner", tools_condition)
    graph.add_edge("tools", "reasoner")

    return graph.compile()
