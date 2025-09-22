from state import State
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
load_dotenv()
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from generate_node import generate_node
from reflection_node import reflection_node


# Define LLM
llm = ChatGroq(model="llama-3.1-8b-instant")


# Create Graph

graph_builder=StateGraph(State)

# Add Nodes

Generate="Generate"
Reflect="Reflector"

graph_builder.add_node(Generate,generate_node)
graph_builder.add_node(Reflect,reflection_node)
graph_builder.set_entry_point(Generate)

def should_continue(input:State):
    generation=input["generation"]
    if len(generation)>1:
        return END
    return Reflect

# Add Edges

graph_builder.add_conditional_edges(Generate,should_continue)
graph_builder.add_edge(Reflect,Generate)

# Compile

graph=graph_builder.compile()

# Export graph as Mermaid and convert to PNG
mermaid_content = graph.get_graph().draw_mermaid()
with open("graph.mmd", "w") as f:
    f.write(mermaid_content)

# Convert to PNG using mmdc
import subprocess
subprocess.run(["npx", "mmdc", "-i", "graph.mmd", "-o", "graph.png"], shell=True)

if __name__=="__main__":

    desc="""
    We are building a new feature for an e-commerce platform that allows users to create custom product bundles. A user should be able to choose multiple products, apply bundle-level discounts, and save the bundle for future purchases. This feature should also support sharing bundles via a unique link. The goal is to increase average order value and enable social sharing.

    Key goals:
    - Improve user experience around bulk buying.
    - Increase revenue via bundled discounts.
    - Encourage sharing and reorders.
    """

    input={"description":desc,"generation":[],"feedback":""}
    response=graph.invoke(input)
    print(response)

