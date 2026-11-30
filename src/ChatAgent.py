import RAG

from typing import Annotated, Union, Optional, TypedDict, Sequence
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage 
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI, OpenAIEmbeddings


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

class chat_agent():
    def __init__(self, modelname, base_url, max_tokens):
        llm_model = ChatOpenAI(
            model=modelname,       # or whichever model you started
            api_key="lm-studio",     # dummy key
            base_url=base_url,
            temperature=0,
            max_tokens=max_tokens
        )

        @tool
        def do_query(query: str) -> list[str]:
            """Performs a query to the RAG's Vector Database"""
            query = "TODO"
            return RAG.search(query)

        @tool
        def upload_files(source: str):
            """Processes and Uploads files to the RAG's Vector Database"""
            RAG.upload(source)
            print("Source successfully upload")
            

        def llm(state: AgentState) -> AgentState:
            system_prompt = SystemMessage(content = f"""
            You're a ChatBot inside a RAG (Retrieval Augmented Generation) system. You main purpose is to answer user prompts with either your knowledge or the documents retrieved.

            You have at your disposal 2 tools: 'do_query' and 'upload_files'
            
            Instructions:
                1. If the user asks you to store or update some a file or files stored in a folder use the 'upload_files'.
                2. If the user prompts you a question, first create a prompt and execute the 'do_query' tool with said query and answer the user with the documents retrieved.
                3. Always write the answers with the same language as the user's prompt.AgentState
            """)
            response = llm_model.invoke([system_prompt] + list(state["messages"]))
            return {"messages": [response]}

        tools = [do_query, upload_files]
        llm_model.bind_tools(tools)

        graph = StateGraph(AgentState)

        graph.add_node("llm", chat_agent)
        graph.add_node("tools", ToolNode(tools))

        graph.add_edge(START, "llm")

        graph.add_conditional_edges(
            "llm",
            tools_condition,
            {
                "tools": "tools",
                END: END
            }
        )
        graph.add_edge("tools", "llm")

        Raggie = graph.compile()

