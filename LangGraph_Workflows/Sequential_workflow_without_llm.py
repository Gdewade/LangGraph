from langgraph.graph import StateGraph,START,END
from typing import TypedDict

# state
class PercentageCalculator(TypedDict):
    total_mark : int
    obtained_mark : int
    percentage : float
    grade : str

def CalculatePercentage(state:PercentageCalculator):
    tm = state['total_mark']
    obm = state['obtained_mark']
    percentage = (obm/tm)*100
    state['percentage'] = percentage
    return state

def Grade(state:PercentageCalculator):
    if state['percentage'] > 90:
        state['grade'] = "A"
    elif state['percentage'] > 75:
        state['grade'] = "B"
    elif state['percentage'] > 55:
        state['grade'] = "C"
    else:
        state['grade'] = "D"

    return state

graph = StateGraph(PercentageCalculator)

graph.add_node("CalculatePercentage",CalculatePercentage)
graph.add_node("Grade",Grade)

graph.add_edge(START,"CalculatePercentage")
graph.add_edge("CalculatePercentage","Grade")
graph.add_edge("Grade",END)

workflow = graph.compile()
result = workflow.invoke({"total_mark":500,"obtained_mark":457})
print(result)