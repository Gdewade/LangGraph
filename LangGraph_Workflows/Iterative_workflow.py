from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")

class Blog(TypedDict):
    topic:str
    blog:str
    iteration:int
    feedback:str
    status:str

def createblog(state:Blog):

    blogtopic=state["topic"]
    prompt = f"Write a short 5 line blog on {blogtopic}, give blog accordingly {state["feedback"]}"
    properblog = llm_model.invoke(prompt)
    state['blog'] = properblog.content

    return {"blog":state['blog'],"iteration":state["iteration"] + 1}

def Evaluater(state:Blog):
    givenblog = state['blog']

    prompt = f"Evaluate this blog ({givenblog}) on, grammer,sentence framing and quality of content - give only Aprove or Reject in output."
    status = llm_model.invoke(prompt)
    state['status'] = status.content

    if state['status'] == "Approve":
        return { "status":state["status"]}
    else:
        state['feedback'] = "blog is not good neet to improve"
        return {
            "status":state['status'],
            "feedback":state['feedback']
        }


def navigator(state:Blog):

    if state["iteration"] >= 5:
        return "end"
    elif state['iteration'] == "Approve":
        return "postblog"
    else:
        return "rewrite"

def postblog(state : Blog): 
    print("blog is ready to publish on website") 
    print("blog:",state["blog"])
    return {}

graph = StateGraph(Blog) 

graph.add_node("createblog",createblog) 
graph.add_node("Evaluater",Evaluater) 
graph.add_node("postblog",postblog) 

graph.add_edge(START , "createblog") 
graph.add_edge("createblog","Evaluater") 
graph.add_conditional_edges("Evaluater",navigator,
                            {"end":END,"postblog":"postblog","rewrite":"createblog" })  
graph.add_edge("postblog",END)

workflow = graph.compile() 
outputres = workflow.invoke({"topic":"","feedback":"","iteration": 0})
print(outputres) 