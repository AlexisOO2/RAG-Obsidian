from pydantic import BaseModel
from typing import Annotated, Union, Optional, TypedDict, Sequence
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage 
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

BASE_URL = "http://127.0.0.1:1234/v1"

llm_model = ChatOpenAI(
    model="gemma-4-e4b-it-qat",       # or whichever model you started
    api_key="lm-studio",     # dummy key
    base_url=BASE_URL,
    temperature=0,
    max_tokens=1000
)

document_content = ""

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

@tool
def update_document_content(correction: str) -> str:
    """Actualiza los contenidos del documento que actualmente esta siendo correjido"""

    global document_content
    document_content = correction
    print("documento correjido")
    return f"""El documento ha sido actualizado correctamente. El estado actual del documento es {document_content}"""



tools = [update_document_content]
llm_model.bind_tools(tools)

def correction_agent(state: AgentState) -> AgentState:
    global document_content
    
    system_prompt = SystemMessage(content=f"""
    Eres un corrector ortográfico multilenguaje.
    Estado actual del documento:
    ---
    {document_content}
    ---

    Instrucciones:
    1. Revisa el documento y propone una corrección clara al usuario.
    2. Si el usuario acepta/confirma la propuesta, DEBES llamar a la herramienta `update_document_content` pasándole el texto corregido.
    3. Si el usuario descarta o pide cambios, propone una alternativa diferente sin llamar a la herramienta.
    """)

    # Se invoca el modelo una sola vez por turno de conversación
    response = llm_model.invoke([system_prompt] + list(state["messages"]))
    print("Document =", document_content)
    return {"messages": [response]}

# 2. Definición del grafo utilizando las condiciones estándar de LangGraph
graph = StateGraph(AgentState)

graph.add_node("correction_agent", correction_agent)
graph.add_node("tools", ToolNode(tools))

graph.add_edge(START, "correction_agent")

# Redirige a 'tools' si el LLM generó un tool_call, o a END si terminó de hablar
graph.add_conditional_edges(
    "correction_agent",
    tools_condition,
    {
        "tools": "tools",
        END: END
    }
)
graph.add_edge("tools", "correction_agent")

corrector_agent = graph.compile()

chunks = []

for i, doc in enumerate(chunks):
    global document_content
    document_content = doc.page_content
    print("-"*25, i, "-"*25)
    # Turno 1: El agente propone la corrección
    state = corrector_agent.invoke({"messages": [HumanMessage(content="Por favor revisa el documento.")]})
    print("AI:", state["messages"][-1].content)

    # Turno 2: El usuario confirma y el agente ejecuta la tool
    user_input = input("Usuario: ") # p.ej. "confirma"
    state = corrector_agent.invoke({"messages": state["messages"] + [HumanMessage(content=user_input)]})
    print("AI:", state["messages"][-1].content)
