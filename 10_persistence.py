
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
import operator
load_dotenv()

# llm model defined
llm = ChatOpenAI()

# create the graph state
class JokeState(TypedDict):
    topic: str
    joke: str
    explaination: str


def generate_joke(state: JokeState):
    prompt = f'generate a joke on the topic {state["topic"]}'
    response = llm.invoke(prompt).content
    return {'joke': response}


def generate_joke_explaination(state: JokeState):
    prompt = f'write an explanation for the joke - {state["joke"]}'
    response = llm.invoke(prompt).content
    return {'explaination': response}


# create the state graph
graph = StateGraph(JokeState)

# add node to your graph
graph.add_node('generate_joke', generate_joke)
graph.add_node('generate_joke_explaination', generate_joke_explaination)

# add edges to your graph
graph.add_edge(START, 'generate_joke')
graph.add_edge('generate_joke', 'generate_joke_explaination')
graph.add_edge('generate_joke_explaination', END)

# creating checkpointer for graph state
# store the state data into InRam memory
checkpointer = InMemorySaver()

# compile the graph
workflow = graph.compile(checkpointer=checkpointer)

config1 = {
    "configurable" : {
        "thread_id" : "1"
    }
}
final_state = workflow.invoke(
    {
        "topic" : "Pizza"
    }, 
    config=config1
)
print(f"final_state for Thread-ID1: {final_state}\n")

print(f"Current-State-Snapshot for Thread-ID1: {workflow.get_state(config1)}\n")

print(f"State-Snapshot-History for Thread-ID1: {list(workflow.get_state_history(config1))}\n")


config2 = {
    "configurable" : {
        "thread_id" : "2"
    }
}
final_state = workflow.invoke(
    {
        "topic" : "Pasta"
    }, 
    config=config2
)
print(f"final_state for Thread-ID2: {final_state}\n")

print(f"Current-State-Snapshot for Thread-ID2: {workflow.get_state(config2)}\n")

print(f"State-Snapshot-History for Thread-ID3: {list(workflow.get_state_history(config2))}\n")










