from langgraph.graph import StateGraph,START,END
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from typing import TypedDict,Annotated
from dotenv import load_dotenv
load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")

class Personal_Chatbot(TypedDict):
    messages: Annotated[list,add_messages]

def chatbot(state:Personal_Chatbot):
    response = llm_model.invoke(state["messages"])
    return {"messages":[response]}

memory = InMemorySaver()


graph = StateGraph(Personal_Chatbot)
graph.add_node("chatbot",chatbot)
graph.add_edge(START,"chatbot")
graph.add_edge("chatbot",END)

workflow = graph.compile(checkpointer=memory)
config = {"configurable":{"thread_id":"Convo_1"}}

while True:
    userinput = input("You: ")
    if userinput.lower() == "exit":
        print("Chat end")
        break
    result = workflow.invoke({"messages":[{"role":"user","content":userinput}]},config=config)

    print("AI : ",result["messages"][-1].content)
