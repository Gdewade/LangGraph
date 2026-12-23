from langgraph.graph import StateGraph,START,END
from typing import TypedDict, Annotated
from langchain_openai import ChatOpenAI
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from dotenv import load_dotenv
load_dotenv()

class Chatbot(TypedDict):
    messages:Annotated[list,add_messages]

llm_model = ChatOpenAI(model="gpt-4o-mini")

def Chatbot_node(state:Chatbot):
    response = llm_model.invoke(state['messages'])
    return {"messages":[response]}

graph = StateGraph(Chatbot)

graph.add_node("Chatbot",Chatbot_node)

graph.add_edge(START,"Chatbot")
graph.add_edge("Chatbot",END)

memory = InMemorySaver()

workflow = graph.compile(checkpointer=memory)

config = {"configurable":{"thread_id":"context"}}

while True:

    userinput = input("You: ")

    if userinput.lower() == "exit":
        break

    output = workflow.invoke(
        {
            "messages":[{
                "role":"user","content":userinput
            }]
        },
        config=config
    )

    print("AI : ",output["messages"][-1].content)

    # get saved state
    # save_state = workflow.get_state(config)
    # print(save_state)