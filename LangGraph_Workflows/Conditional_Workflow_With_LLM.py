from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI

llm_model = ChatOpenAI(model="gpt-4o-mini")

class Student(TypedDict):
    total_marks : int
    obtained_marks : int
    percentage : int
    result : str

def calculate_percentage(state:Student):
    percentage = (state['obtained_marks']/state['total_marks']) *100
    return {"percentage":percentage}

def show_result(state:Student):
    if state['percentage'] > 35:
        return "Pass"
    else:
        return "Fail"

def Fail(state:Student):
    prompt = f"Student got percentage {state["percentage"]} out of 100 give some feedback on them"
    output = llm_model.invoke(prompt)
    return {"result":output.content}

def Pass(state:Student):
    prompt = f"Student got percentage {state["percentage"]} out of 100 give some feedback on them"
    output = llm_model.invoke(prompt)
    return {"result":output.content}


graph= StateGraph(Student)

graph.add_node("calculate_percentage",calculate_percentage)
graph.add_node("show_result",show_result)
graph.add_node("Fail",Fail)
graph.add_node("Pass",Pass)

graph.add_edge(START,"calculate_percentage")
graph.add_conditional_edges("calculate_percentage",show_result,
               {"Pass":"Pass","Fail":"Fail"})
graph.add_edge("Fail",END)
graph.add_edge("Pass",END)

app = graph.compile()

user_input = {"total_marks": 500, "obtained_marks": 450}
result  = app.invoke(user_input)
print(result)