
from langgraph.graph import StateGraph, START, END
from typing import TypedDict


# define the graph state using typed-dict concept
class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi: float
    category: str


def calculate_bmi(state: BMIState) -> BMIState:
    bmi = (state['weight_kg']/(state['height_m']**2))
    state['bmi'] = round(bmi, 2)
    return state

def label_bmi(state: BMIState) -> BMIState:
    bmi = state['bmi']
    if bmi<18.5:
        state['category'] = "Underweight"
    else:
        state['category'] = "FIT"
    return state



# define your graph
graph = StateGraph(BMIState)

# add nodes to your graph
graph.add_node('calculate_bmi', calculate_bmi)
graph.add_node('label_bmi', label_bmi)

# add edges to your graph
graph.add_edge(START, 'calculate_bmi')
graph.add_edge('calculate_bmi', 'label_bmi')
graph.add_edge('label_bmi', END)


# compile the graph
workflow = graph.compile()

# execute the graph
initial_state = {"weight_kg" : 20, "height_m" : 1.73}
final_state = workflow.invoke(initial_state)
print(f"Final state: {final_state}")


