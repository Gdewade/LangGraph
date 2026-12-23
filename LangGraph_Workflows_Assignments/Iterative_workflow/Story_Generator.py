from langgraph.graph import StateGraph,START,END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from pydantic import BaseModel,Field
from dotenv import load_dotenv
load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")

# structured output schema

class Generator(BaseModel):
   story : str = Field(description="Generated story")
# langgraph state

class Story_Generator(TypedDict):
    topic : Generator
    iteration : int
    story:str

structured_llm = llm_model.with_structured_output(Generator)

def CreateStory(state:Story_Generator):
    prompt = f"""
            Write a story on {state["topic"]} 
            In number of {state["paragraph"]}.
            """

    response = structured_llm.invoke(prompt)
    return {"story":response.content,"iteration":state['iteration'] + 1}

def Evaluator(state:Story_Generator):
    prompt = f"""
            Evaluate the story of {state["story"]} on grammar,sentence framing and content quality"""

    response = structured_llm.invoke(prompt)
    return {}