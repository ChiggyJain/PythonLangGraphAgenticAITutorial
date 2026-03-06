
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()


# define the graph state
class BatsmanState(TypedDict):
    runs: int
    balls: int
    fours: int
    sixes : int
    sr: float
    bpb: float
    boundary_percent: float
    summary: str

def calculate_sr(state: BatsmanState) -> BatsmanState:
    state['sr'] = round((state['runs']/state['balls'])/100, 2)
    return {'sr': state['sr']}


def calculate_bpb(state: BatsmanState) -> BatsmanState:
    state['bpb'] = round(state['balls']/(state['fours']+state['sixes']), 2)
    return {'bpb': state['bpb']}

def calculate_boundary_percent(state: BatsmanState) -> BatsmanState:
    state['boundary_percent'] = round((((state['fours']*4)+(state['sixes'])*6)/state['runs'])*100, 2)
    return {'boundary_percent': state['boundary_percent']}

def summary(state: BatsmanState) -> BatsmanState:
    summary = f"""
    Strike Rate: {state['sr']}\n
    Balls Per Boundary: {state['bpb']}\n
    Boundary Percent: {state['boundary_percent']}
    """
    state['summary'] = summary
    return {'summary': state['summary']}




# create the state graph
graph = StateGraph(BatsmanState)

# add nodes to your graph
graph.add_node('calculate_sr', calculate_sr)
graph.add_node('calculate_bpb', calculate_bpb)
graph.add_node('calculate_boundary_percent', calculate_boundary_percent)
graph.add_node('summary', summary)

# add edges to your graph
graph.add_edge(START, 'calculate_sr')
graph.add_edge(START, 'calculate_bpb')
graph.add_edge(START, 'calculate_boundary_percent')
graph.add_edge('calculate_sr', 'summary')
graph.add_edge('calculate_bpb', 'summary')
graph.add_edge('calculate_boundary_percent', 'summary')
graph.add_edge('summary', END)

# compile the graph
workflow = graph.compile()

# execute the graph
initial_state = {'runs' : 100, 'balls' : 30, 'fours' : 16, 'sixes' : 12}
final_state = workflow.invoke(initial_state)
print(f"Final state: {final_state}")









