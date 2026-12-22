from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()

class BlogState(TypedDict):
    topic:str
    title:str
    blog:str

llm_model = ChatOpenAI(model="gpt-4o-mini")

def writetitle(state:BlogState):
    prompt = f"Write a proper and professional one line title for blog on {state['topic']}"
    state['title'] = llm_model.invoke(prompt)
    return {'title':state['title']}

def writeblog(state:BlogState):
    prompt = f"Write a proper and professional 5 line short blog for {state['topic']}"
    state['blog']=llm_model.invoke(prompt)
    return {'blog':state['blog']}

def showresult(state:BlogState):
    print("Title : ",state["title"])
    print("Blog : ",state['blog'])
    return {}

graph = StateGraph(BlogState)

graph.add_node("writetitle",writetitle)
graph.add_node("writeblog",writeblog)
graph.add_node("showresult",showresult)

graph.add_edge(START,"writetitle")
graph.add_edge(START,"writeblog")
graph.add_edge("writetitle","showresult")
graph.add_edge("writeblog","showresult")
graph.add_edge("showresult",END)

workflow = graph.compile()

userinput = {"topic":"India"}
output_result = workflow.invoke(userinput)
print(output_result)
