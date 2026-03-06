
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

# llm model defined
model = ChatOpenAI()

# define the graph state
class BlogState(TypedDict):
    title: str
    outline: str
    content: str


def create_outline(state: BlogState) -> BlogState:
    # fetch the title
    title = state['title']
    prompt = f"Generate a detailed outline for a blog on the topic: {title}"
    outline = model.invoke(prompt).content
    state['outline'] = outline
    return state

def create_blog(state: BlogState) -> BlogState:
    # fetch the title, outline
    title = state['title']
    outline = state['outline']
    prompt = f"Write a detailed blog on the title - {title} using the following outline \n{outline}"
    content = model.invoke(prompt).content
    state['content'] = content
    return state



# create the state graph
graph = StateGraph(BlogState)

# add nodes to your graph
graph.add_node('create_outline', create_outline)
graph.add_node('create_blog', create_blog)

# add edges to your graph
graph.add_edge(START, 'create_outline')
graph.add_edge('create_outline', 'create_blog')
graph.add_edge('create_blog', END)

# compile the graph
workflow = graph.compile()

# execute the graph
initial_state = {'title' : "Use of Python in AI"}
final_state = workflow.invoke(initial_state)
print(f"final_state: {final_state}")











