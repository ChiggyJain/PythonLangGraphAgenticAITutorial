
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
import operator
load_dotenv()


# llm model defined
llm = ChatOpenAI()


# graph state defined
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    # take user query from state
    messages = state['messages']
    # send to llm
    response = llm.invoke(messages)
    # response store into state
    return {
        "messages" : [response]
    }


# creating checkpointer 
checkpointer = MemorySaver()

# create the state graph
graph = StateGraph(ChatState)

# add node to your graph
graph.add_node('chat_node', chat_node)
    
# add edge to your graph
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)


# compile the graph
chatbot = graph.compile(checkpointer=checkpointer)

# execute the graph
initial_state = {
    "messages" : [
        HumanMessage(
            content="What is the capital of India?"
        )
    ]
}
# final_state = chatbot.invoke(initial_state)
# print(f"Final state: {final_state}\n")

thread_id = '1'
while True:
    user_message = input('Type here: ')
    print(f"User Message: {user_message}\n")
    if user_message.strip().lower() in ["exit", "quit", "bye"]:
        break
    initial_state = {
        "messages" : [
            HumanMessage(
                content=user_message 
            )
        ]
    }
    config = {
        "configurable" : {
            "thread_id" : thread_id
        }
    }
    final_state = chatbot.invoke(initial_state, config=config)
    print(f"AI Response: {final_state['messages'][-1].content}\n")
    










