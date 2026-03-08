
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.prebuilt import ToolNode, tools_condition
load_dotenv()


# llm model defined
llm = ChatOpenAI(model='gpt-4o-mini')

# loading the pdf document
loader = PyPDFLoader("intro-to-ml.pdf")
docs = loader.load()
print(f"Len-Docs: {len(docs)}")

# splitting the documents
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(docs)
print(f"Len-Chunks: {len(chunks)}")

# embedding the model of splitted chunks documents
embeddings = OpenAIEmbeddings(model='text-embedding-3-small')
vector_store = FAISS.from_documents(chunks, embeddings)
print(f"vector_store: {vector_store}")

# retriever of vectore store
retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={'k':4})
# result = retriever.invoke("What is a decision tree")
# print(f"result: {result}")


# llm tools defined
@tool
def rag_tool(query):
    """
    Retrieve relevant information from the pdf document.
    Use this tool when the user asks factual / conceptual questions
    that might be answered from the stored documents.
    """
    result = retriever.invoke(query)
    context = [doc.page_content for doc in result]
    metadata = [doc.metadata for doc in result]
    return {
        'query': query,
        'context': context,
        'metadata': metadata
    }

tools = [rag_tool]
llm_with_tools = llm.bind_tools(tools)


# graph state defined
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# graph node function
def chat_node(state: ChatState):
    messages = state['messages']
    response = llm_with_tools.invoke(messages)
    return {'messages': [response]}

tool_node = ToolNode(tools)


# defined the state graph
graph = StateGraph(ChatState)

# adding nodes to graph
graph.add_node('chat_node', chat_node)
graph.add_node('tools', tool_node)

# adding edges to graph
graph.add_edge(START, 'chat_node')
graph.add_conditional_edges('chat_node', tools_condition)
graph.add_edge('tools', 'chat_node')

# compile the graph
chatbot = graph.compile()

# executing the graph
result = chatbot.invoke(
    {
        "messages": [
            HumanMessage(
                content=(
                    "Using the pdf notes, explain how to find the ideal value of K in KNN"
                )
            )
        ]
    }
)
print(result['messages'][-1].content)

















