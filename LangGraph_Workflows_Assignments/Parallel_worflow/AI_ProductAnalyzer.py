
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict
from pydantic import BaseModel, Field

load_dotenv()

llm_model = ChatOpenAI(model="gpt-4o-mini")


# Structured output schema
class ProductInfo(BaseModel):
    product_name: str = Field(description="Name of the product")
    features: list[str] = Field(description="Five product features")
    advantages: list[str] = Field(description="Three advantages")
    disadvantages: list[str] = Field(description="Three disadvantages")


# LangGraph state
class Product(TypedDict):
    Product_name: str
    product_info: ProductInfo


# LLM with structured output
structured_llm = llm_model.with_structured_output(ProductInfo)


def analyze_product(state: Product):

    prompt = f"""
    Analyze this product: {state['Product_name']}

    Give:
    1. Five features
    2. Three advantages
    3. Three disadvantages

    Return accurate and concise information.
    """

    response = structured_llm.invoke(prompt)

    return {"product_info": response}


def output(state: Product):

    print("\n--- Product Information ---")

    info = state["product_info"]

    print("\nProduct Name:", info.product_name)

    print("\nFeatures:")
    for feature in info.features:
        print("-", feature)

    print("\nAdvantages:")
    for advantage in info.advantages:
        print("-", advantage)

    print("\nDisadvantages:")
    for disadvantage in info.disadvantages:
        print("-", disadvantage)


# Create workflow
workflow = StateGraph(Product)

workflow.add_node("analyze_product", analyze_product)
workflow.add_node("output", output)

workflow.add_edge(START, "analyze_product")
workflow.add_edge("analyze_product", "output")
workflow.add_edge("output", END)

app = workflow.compile()

user_input = {
    "Product_name": input("Enter a product name: ")
}

result = app.invoke(user_input)
