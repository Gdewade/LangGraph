from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class Student(TypedDict):
    eng:float
    maths:float
    sci:float
    total_marks : float
    obtained_marks:float
    percentage:float
    avg:float

def total_marks(state:Student):
    total = state["eng"] + state["maths"] + state["sci"]
    return {"total_marks":total}

def percentage(state: Student):
    tm = state["eng"] + state["maths"] + state["sci"]
    per = (tm / 300) * 100
    return {"percentage": per}

def average(state:Student):
   average = state['eng'] + state['maths'] + state['sci']
   return {"avg":average/3}

workflow = StateGraph(Student)
workflow.add_node("total_marks",total_marks)
workflow.add_node("percentage",percentage)
workflow.add_node("average",average)

workflow.add_edge(START,"total_marks")
workflow.add_edge(START,"percentage")
workflow.add_edge(START,"average")
workflow.add_edge("total_marks", END)
workflow.add_edge("percentage", END)
workflow.add_edge("average", END)

app = workflow.compile()

result = app.invoke({
    "eng": 85,
    "maths": 75,
    "sci": 90
})

print("Total Marks:", result["total_marks"])
print("Percentage:", result["percentage"])
print("Average:", result["avg"])
