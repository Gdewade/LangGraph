from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class Stu_Grade(TypedDict):
    total_marks:int
    obtained_marks : int
    percentage:float
    grade:str

def Percentage(state:Stu_Grade):
    tm = state["total_marks"]
    om = state["obtained_marks"]
    per = (om / tm )*100
    state['percentage'] = per
    return state

def Grades(state:Stu_Grade):
    if state["percentage"] > 50 :
        state["grade"] = "A"
    elif state["percentage"] < 50:
        state["grade"] = "B"
    return state

graph = StateGraph(Stu_Grade)

graph.add_node("Percentage",Percentage)
graph.add_node("Grades",Grades)

graph.add_edge(START,"Percentage")
graph.add_edge("Percentage","Grades")
graph.add_edge("Grades",END)

workflow = graph.compile()

output = workflow.invoke({"total_marks":500,"obtained_marks":450})
print(output)




