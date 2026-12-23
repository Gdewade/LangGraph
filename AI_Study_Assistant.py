from langgraph.graph import START,END,StateGraph
from langchain_openai import ChatOpenAI
from typing import TypedDict,Annotated
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from dotenv import load_dotenv
load_dotenv()

class StudyAssistant(TypedDict):
    messages : Annotated[list,add_messages]
    student_name: str
    subjects:list
    learning_topics:list
    previous_questions:list


llm_model = ChatOpenAI(model = "gpt-4o-mini")

def study_assistant(state:StudyAssistant):
    name = state.get("student_name","Student")
    subjects = state.get("subjects",[])
    topics = state.get("learning_topics",[])
    questions = state.get("previous_questions",[])

    user_question = state["messages"][-1].content

    prompt = f"""
    You are an AI Study Assistant.
    
    Student Name:{name}
    Subjects:{subjects}
    topics : {topics}
    previous questions:{questions}

    Help the student with their studies.
    Explain concepts in simple language.
    Remeber their learning context.
    
    current question:{user_question}"""

    response = llm_model.invoke(prompt)
    return {"messages":[response],"previous_question":[user_question]}


memory = InMemorySaver()

graph = StateGraph(StudyAssistant)
graph.add_node("study_assistant",study_assistant)
graph.add_edge(START,"study_assistant")
graph.add_edge("study_assistant",END)

workflow = graph.compile(checkpointer=memory)
config = {"configurable":{"thread_id":"student_convo"}}

initial_state = {
    "messages": [],
    "student_name": "Gayatri",
    "subjects": ["Computer Science", "Artificial Intelligence"],
    "learning_topics": ["Python", "LangChain", "LangGraph"],
    "previous_questions": []
}

while True:

    userinput = input("You: ")

    if userinput.lower() == "exit":
        print("Terminated")
        break

    result = workflow.invoke({
        **initial_state,
        "messages":
        [{
            "role":"user","content":userinput
            }]},
            config=config)

    print("AI : ",result["messages"][-1].content)