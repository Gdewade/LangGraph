
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")


# Structured output schema
class Person_Info(BaseModel):
    final_response: str = Field(
        description="Voting eligibility message"
    )


# LangGraph State
class Voting(TypedDict):
    Person_name: str
    Age: int
    final_response: str


structured_llm = llm_model.with_structured_output(Person_Info)


def Eligible(state: Voting):

    prompt = f"""
    Name: {state['Person_name']}
    Age: {state['Age']}

    This person is eligible for voting.
    Give them a thank you message.
    """

    response = structured_llm.invoke(prompt)

    return {"final_response": response.final_response}


def Not_Eligible(state: Voting):

    prompt = f"""
    Name: {state['Person_name']}
    Age: {state['Age']}

    This person is not eligible for voting.
    Tell them politely that they must be at least 18.
    """

    response = structured_llm.invoke(prompt)

    return {"final_response": response.final_response}


def checker(state: Voting):

    if state["Age"] >= 18:
        return "Eligible"
    else:
        return "Not_Eligible"


workflow = StateGraph(Voting)

workflow.add_node("Eligible", Eligible)
workflow.add_node("Not_Eligible", Not_Eligible)

workflow.add_conditional_edges(
    START,
    checker,
    {
        "Eligible": "Eligible",
        "Not_Eligible": "Not_Eligible"
    }
)

workflow.add_edge("Eligible", END)
workflow.add_edge("Not_Eligible", END)

app = workflow.compile()


user_input = {
    "Person_name": input("Enter Your Name: "),
    "Age": int(input("Enter Your Age: "))
}

result = app.invoke(user_input)

print("\n--- Voting Eligibility Result ---")
print(result["final_response"])
