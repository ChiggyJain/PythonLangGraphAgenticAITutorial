
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import operator
import random
load_dotenv()


# create the graph state
class QuadState(TypedDict):
    a: int
    b: int
    c: int
    equation: str
    discrimination: float
    result: str


def show_equation(state: QuadState) -> QuadState:
    equation = f"{state['a']}x2{state['b']}x{state['c']}"
    return {'equation' : equation}   

def calculate_discrimination(state: QuadState) -> QuadState:
    discrimination = state['b']**2-(4*state['a']*state['c'])
    return {'discrimination' : discrimination}   

def real_roots(state: QuadState) -> QuadState:
    return {'result' : random.choices([0,1,2], k=1)[0]}   

def repeated_roots(state: QuadState) -> QuadState:
    return {'result' : random.choices([0,1,2], k=1)[0]}   

def no_real_roots(state: QuadState) -> QuadState:
    return {'result' : random.choices([0,1,2], k=1)[0]}   

def check_condition(state: QuadState) -> Literal["real_roots", "repeated_roots", "no_real_roots"]:
    if state['discrimination']>0:
        return "real_roots"
    elif state['discrimination'] == 0:
        return "repeated_roots"
    else:
        return "no_real_roots"




# create the state graph
graph = StateGraph(QuadState)

# add nodes to your graph
graph.add_node('show_equation', show_equation)
graph.add_node('calculate_discrimination', calculate_discrimination)
graph.add_node('real_roots', real_roots)
graph.add_node('repeated_roots', repeated_roots)
graph.add_node('no_real_roots', no_real_roots)

# add edges to your graph
graph.add_edge(START, 'show_equation')
graph.add_edge('show_equation', 'calculate_discrimination')
graph.add_conditional_edges('calculate_discrimination', check_condition)
graph.add_edge('real_roots', END)
graph.add_edge('repeated_roots', END)
graph.add_edge('no_real_roots', END)



# compile the graph
workflow = graph.compile()

# execute the graph
initial_state = {'a':1, 'b':2, 'c':3}
finial_state = workflow.invoke(initial_state)
print(f"Final state: {finial_state}")










