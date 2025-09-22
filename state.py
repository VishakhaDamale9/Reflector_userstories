from typing import TypedDict,Annotated
from langgraph.graph.message import add_messages

class State(TypedDict):
    description: str
    generation: Annotated[list,add_messages]
    feedback: str

