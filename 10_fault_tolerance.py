
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langgraph.checkpoint.memory import InMemorySaver
import time
load_dotenv()


# create the graph state
class CrashState(TypedDict):
    input: str
    step1: str
    step2: str
    step3: str

def step1(state:CrashState):
    print(f"Step1 is executed")
    return {
        "input" : state['input'],
        "step1" : "done"
    }    

def step2(state:CrashState):
    print("⏳ Step 2 hanging... now manually interrupt from the notebook toolbar (STOP button)")
    time.sleep(30)
    return {
        "step2" : "done"
    }

def step3(state:CrashState):
    print("✅ Step3 executed")
    return {"step3": "done"} 


# cretae the graph
graph = StateGraph(CrashState)

# add node to your graph
graph.add_node('step1', step1)
graph.add_node('step2', step2)
graph.add_node('step3', step3)

# add edges to your graph
graph.add_edge(START, 'step1')
graph.add_edge('step1', 'step2')
graph.add_edge('step2', 'step3')
graph.add_edge('step3', END)

# creatting checkpointer for graph
checkpointer = InMemorySaver()

# compile the graph
workflow = graph.compile(checkpointer=checkpointer)

# execute the graph
try:
    print("▶️ Running graph: Please manually interrupt during Step 2...")
    workflow.invoke({"input": "start"}, config={"configurable": {"thread_id": 'thread-1'}})
except KeyboardInterrupt:
    print("❌ Kernel manually interrupted (crash simulated).")


print("\n🔁 Re-running the graph to demonstrate fault tolerance...")
final_state = workflow.invoke(None, config={"configurable": {"thread_id": 'thread-1'}})
print("\n✅ Final State:", final_state)




