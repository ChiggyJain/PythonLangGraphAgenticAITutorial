
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# parent and subgraph llm model defined
parent_llm = ChatOpenAI(model='gpt-4o-mini')
subgraph_llm = ChatOpenAI(model='gpt-4o')

# shared graph state between parent and subgraph
class SharedState(TypedDict):
    question: str
    answer_eng: str
    answer_hin: str


# subgraph node function
def translate_text(state: SharedState):
    prompt = f"""
        Translate the following text to Hindi.
        Keep it natural and clear. Do not add extra content.
        Text: {state["answer_eng"]}
        """.strip()
    translated_text = subgraph_llm.invoke(prompt).content
    return {'answer_hin': translated_text}


# subgraph builder
subgraph_builder = StateGraph(SharedState)
subgraph_builder.add_node('translate_text', translate_text)
subgraph_builder.add_edge(START, 'translate_text')
subgraph_builder.add_edge('translate_text', END)
subgraph = subgraph_builder.compile()


# parent graph node function
def generate_answer(state: SharedState):
    answer = parent_llm.invoke(f"You are a helpful assistant. Answer clearly.\n\nQuestion: {state['question']}").content
    return {'answer_eng': answer}


# parent graph builder
parent_builder = StateGraph(SharedState)
parent_builder.add_node("answer", generate_answer)
parent_builder.add_node("translate", subgraph)
parent_builder.add_edge(START, 'answer')
parent_builder.add_edge('answer', 'translate')
parent_builder.add_edge('translate', END)
parent_graph = parent_builder.compile()
parent_result = parent_graph.invoke({'question': 'What is quantum physics'})
print(f"parent_result: {parent_result}")

















