
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# subgraph state defined
class SubState(TypedDict):
    input_text: str
    translated_text: str

# subgraph llm model defined
subgraph_llm = ChatOpenAI(model='gpt-4o')

# subgraph node function
def translate_text(state: SubState):
    prompt = f"""
        Translate the following text to Hindi.
        Keep it natural and clear. Do not add extra content.
        Text: {state["input_text"]}
        """.strip()
    translated_text = subgraph_llm.invoke(prompt).content
    return {'translated_text': translated_text}


# subgraph builder
subgraph_builder = StateGraph(SubState)
subgraph_builder.add_node('translate_text', translate_text)
subgraph_builder.add_edge(START, 'translate_text')
subgraph_builder.add_edge('translate_text', END)
subgraph = subgraph_builder.compile()


# parent graph state
class ParentState(TypedDict):
    question: str
    answer_eng: str
    answer_hin: str
    
# parent graph llm model defined
parent_llm = ChatOpenAI(model='gpt-4o-mini')

# parent graph node function
def generate_answer(state: ParentState):
    answer = parent_llm.invoke(f"You are a helpful assistant. Answer clearly.\n\nQuestion: {state['question']}").content
    return {'answer_eng': answer}

# parent graph node function
def translate_answer(state: ParentState):
    # call the subgraph
    result = subgraph.invoke({'input_text': state['answer_eng']})
    return {'answer_hin': result['translated_text']}


# parent graph builder
parent_builder = StateGraph(ParentState)
parent_builder.add_node("answer", generate_answer)
parent_builder.add_node("translate", translate_answer)
parent_builder.add_edge(START, 'answer')
parent_builder.add_edge('answer', 'translate')
parent_builder.add_edge('translate', END)
parent_graph = parent_builder.compile()
parent_result = parent_graph.invoke({'question': 'What is quantum physics'})
print(f"parent_result: {parent_result}")

















