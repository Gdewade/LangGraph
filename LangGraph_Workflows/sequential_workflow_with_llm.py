from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm_obj = ChatOpenAI(model="gpt-4o-mini")

class BlogState(TypedDict):
    title:str
    blog:str
    blogsummary:str

def WriteBlog(state:BlogState):
    prompt = f"Write a short and seo friendly blog on {state["title"]}"
    state['blog'] = llm_obj.invoke(prompt)
    return state

def summary(state:BlogState):
    prompt:f"write a 5 line summary of given blog {state['blog']}"
    state['blogsummary'] = llm_obj.invoke(prompt)
    return state

graph = StateGraph(BlogState)

graph.add_node("WriteBlog",WriteBlog)
graph.add_node("summary",summary)

graph.add_edge(START,"WriteBlog")
graph.add_edge("WriteBlog","summary")
graph.add_edge("summary",END)

workflow = graph.compile()

userinput = {'title':"India"}
output = workflow.invoke(userinput)

print(output['blogsummary'])

