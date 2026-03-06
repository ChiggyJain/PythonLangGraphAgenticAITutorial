
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

# llm model defined
model = ChatOpenAI()

# create a graph state
class LLMState(TypedDict):
    question: str
    answer: str

def llm_qa(state: LLMState) -> LLMState:
    # extract the question from the state
    question = state['question']
    # invoke the llm model with prompt
    prompt = f"Answer the following question: {question}"
    # extract the response from llm model
    llm_response_content = model.invoke(prompt).content
    # updating the graph state
    state['answer'] = llm_response_content
    return state


# create state graph
graph = StateGraph(LLMState)

# add nodes to your graph
graph.add_node('llm_qa', llm_qa)

# add edges to your graph
graph.add_edge(START, 'llm_qa')
graph.add_edge('llm_qa', END)

# compile the graph
workflow = graph.compile()

# execute the graph
initial_state = {'question' : "Tell me about python in 500 characters"}
final_state = workflow.invoke(initial_state)
print(f"Final state: {final_state}")







