from langgraph.graph import StateGraph,START,END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")

class Email(TypedDict):
    email:str
    purpose : str
    subject:str
    body:str

def subject(state:Email):
    prompt = f"Generate a one line subject for {state["purpose"]}"
    response = llm_model.invoke(prompt)
    return {"subject":response.content}

def body(state:Email):
    prompt = f"Generate a 10 lin professional email for {state["subject"]}"
    response = llm_model.invoke(prompt)
    return {"body":response.content}

def final_mail(state:Email):
    print("Purpose of the mail :",state['purpose'])
    print("Subject : ",state["subject"])
    print("Body : ",state["body"])

    return{}

workflow = StateGraph(Email)

workflow.add_node("subject",subject)
workflow.add_node("body",body)
workflow.add_node("final_mail",final_mail)

workflow.add_edge(START,'subject')
workflow.add_edge('subject','body')
workflow.add_edge('body','final_mail')
workflow.add_edge('final_mail',END)

app = workflow.compile()

user_input = {"purpose":"For taking leave tommorow"}
result = app.invoke(user_input)
print("\n--- Generated Email ---")
print("Subject:", result["subject"])
print("Body:", result["body"])