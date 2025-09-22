
from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq


def generate_node(input:State)->State:
    description=input["description"]
    feedback=input["feedback"]
    story=input["generation"]

    text = """
        You are a Technical Product Manager with expertise in crafting high-quality user stories. 

        Given the following inputs:

        - Product Description
        - Previously generated User Stories (optional)
        - Feedback on those stories (optional)

        Your task is to generate **5 well-structured User Stories**, each with clearly defined **Acceptance Criteria**.

        Instructions:
        - If previous stories and feedback are provided, refine and improve them using the feedback.
        - If either is missing, generate new stories directly from the product description.

        Product Description: {description}

        Previous Stories (optional): {stories}

        Feedback (optional): {feedback}
        """

    prompt=PromptTemplate(
        input_variables=["description","stories","feedback"],
        template=text
    )

    llm=ChatGroq(model="llama-3.1-8b-instant")

    chain=prompt | llm

    result=chain.invoke(
        {
            "description":description,
            "stories":story,
            "feedback":feedback

        }
    )
    response=result.content

    return {
        **input,
        "generation":response
    }