from langgraph.graph import START,END,StateGraph
from langchain_openai import ChatOpenAI
from typing import TypedDict,Annotated

from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph.message import add_messages

from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

from dotenv import load_dotenv
load_dotenv()


class Chat(TypedDict):
    messages:Annotated[list,add_messages]

llm_model = ChatOpenAI(model="gpt-4o-mini")
search_tool = DuckDuckGoSearchRun()

@tool
def percentage_calculator(obtained_marks:float,total_marks:float)->float:
    """Calculate percentage using obtained marks and total marks.
    Example : obtained_marks = 450 total_marks = 500 Returns = 90.0"""
    percentage = (obtained_marks/total_marks) * 100
    return round(percentage)

tools = [search_tool,percentage_calculator]
llm_with_tools = llm_model.bind_tools(tools)

def chatbot(state:Chat):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages":[response]}

graph = StateGraph(Chat)

graph.add_node("chatbot",chatbot)
graph.add_node("tools",ToolNode(tools))

graph.add_edge(START,"chatbot")
graph.add_conditional_edges("chatbot",tools_condition)

graph.add_edge("tools","chatbot")
graph.add_edge("chatbot",END)

workflow = graph.compile()

messages = []

while True:
    userinput = input("\n You:")
    if userinput.lower() == "exit":
        print("Chatbot Stopped !!")
        break
    messages.append(HumanMessage(content = userinput))
    output = workflow.invoke({
        "messages":messages
    })
    messages = output["messages"]
    print("AI : ",messages[-1].content)

    