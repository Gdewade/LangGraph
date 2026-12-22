from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class CalculatorSchema(TypedDict):
    num:int
    square:int
    cube:int

def findsquare(state:CalculatorSchema):
    state['square'] = state['num'] ** 2
    return {"square":state['square']}

def findcube(state:CalculatorSchema):
    state['cube'] =state['num'] ** 3
    return {'cube':state['cube']}

def showresult(state:CalculatorSchema):
    print("Number is :",state['num'])
    print("Square is : ",state['square'])
    print("Cube is : ",state['cube'])
    return {}

graph = StateGraph(CalculatorSchema)

graph.add_node("findsquare",findsquare)
graph.add_node("findcube",findcube)
graph.add_node("showresult",showresult)

graph.add_edge(START,"findsquare")
graph.add_edge(START,"findcube")
graph.add_edge("findsquare","showresult")
graph.add_edge("findcube","showresult")
graph.add_edge("showresult",END)

workflow = graph.compile()

userinput = {"num":4}
output_result = workflow.invoke(userinput)
print(output_result)
