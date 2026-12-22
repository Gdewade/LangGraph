from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class Emp_Details(TypedDict):
    name : str
    salary : float
    hra : float
    da : float
    pf : float
    gross_salary : float
    net_salary : float

def Details(state:Emp_Details):
    name = input("Enter employee name : ")
    salary = float(input("Enter employee salary : "))
    return {"name":name,"salary":salary}

def calculate_hra_da(state:Emp_Details):
    salary = state['salary']
    hra  = salary * 0.20
    da = salary * 0.10
    return{'hra':hra,'da':da}

def calculate_pf_gross(state:Emp_Details):
    pf = state['salary'] * 0.12
    gross = (state['salary']+state['hra']+state['da'])
    return {"pf":pf,'gross_salary':gross}

def net_salary(state:Emp_Details):
    net = state['gross_salary'] - state['pf']

    print("\n --- Employee Salary Slip ---")

    print("Employee Name :", state["name"])
    print("Salary  :", state["salary"])
    print("HRA           :", state["hra"])
    print("DA            :", state["da"])
    print("PF            :", state["pf"])
    print("Gross Salary  :", state["gross_salary"])
    print("Net Salary    :", net)

    print("----------------------------------")

graph = StateGraph(Emp_Details)

graph.add_node("Details",Details)
graph.add_node("calculate_hra_da",calculate_hra_da)
graph.add_node("calculate_pf_gross",calculate_pf_gross)
graph.add_node("net_salary",net_salary)

graph.add_edge(START,"Details")
graph.add_edge("Details",'calculate_hra_da')
graph.add_edge('calculate_hra_da','calculate_pf_gross')
graph.add_edge('calculate_pf_gross','net_salary')
graph.add_edge('net_salary',END)

workflow = graph.compile()

result = workflow.invoke({
    "name": "",
    "basic_salary": 0.0,
    "hra": 0.0,
    "da": 0.0,
    "pf": 0.0,
    "gross_salary": 0.0,
    "net_salary": 0.0

})