
from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq


def reflection_node(input:State)->State:
    description=input["description"]
    story=input["generation"][-1]

    text = """
    You are an Agile Coach reviewing user stories written by a Technical Product Manager.

    Use the **INVEST** criteria to assess the quality of the user stories:

    - **I – Independent**: Can each story be delivered without tight coupling to others?
    - **N – Negotiable**: Is the story a conversation starter, not a fixed contract?
    - **V – Valuable**: Does the story deliver clear value to the end user or stakeholder?
    - **E – Estimable**: Can the team estimate the story with reasonable accuracy?
    - **S – Small**: Is the story small enough to be completed within a single sprint?
    - **T – Testable**: Are the acceptance criteria clear, specific, and verifiable?

    Given the following:

    User Stories:
    {stories}

    Product Description:

    {description}

    Evaluate the stories on each INVEST principle and identify:
    1. Which principles are met
    2. Which principles are lacking or weak
    3. Specific examples or phrases that violate or uphold INVEST
    4. Suggestions to improve non-compliant stories
    5. Overall assessment and readiness for sprint inclusion

    Give me a Descriptive Feedback in bullet points
    """


    prompt=PromptTemplate(
        input_variables=["stories","description"],
        template=text
    )

    llm=ChatGroq(model="llama-3.1-8b-instant")

    chain=prompt | llm

    result=chain.invoke(
        {
            "stories":story,
            "description":description,
        }
    )
    response=result.content

    return {
        **input,
        "feedback":response
    }