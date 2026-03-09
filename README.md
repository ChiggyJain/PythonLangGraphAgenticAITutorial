# Python LangGraph Agentic AI Tutorial

This repository contains a comprehensive tutorial series on building agentic AI workflows using LangGraph, a framework for creating stateful, multi-actor applications with LLMs.

## Overview

LangGraph is a library for building stateful, multi-actor applications with LLMs, built on top of LangChain. This tutorial covers various patterns and techniques for creating robust AI agents, from simple workflows to advanced features like RAG, human-in-the-loop, and subgraphs.

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (set in `.env` file as `OPENAI_API_KEY`)
- Basic understanding of Python and AI concepts

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the root directory and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Tutorial Files

### 0_test_installation.py
Basic installation test to verify LangGraph is properly installed.

### 1_bmi_workflow.py
Simple workflow that calculates BMI (Body Mass Index) and categorizes it using LangGraph state management.

### 2_simple_llm_workflow.py
Basic LLM integration workflow that answers questions using OpenAI's ChatGPT.

### 3_prompt_chaining.py
Demonstrates prompt chaining by first generating a blog outline, then writing the full blog post.

### 4_batsman_workflow.py
Workflow for analyzing cricket batsman statistics (placeholder for custom logic).

### 5_UPSC_essay_workflow.py
Workflow for generating UPSC (Union Public Service Commission) style essays.

### 6_quadratic_equation_workflow.py
Workflow that solves quadratic equations using AI.

### 7_review_reply_workflow.py
Workflow for generating replies to product reviews.

### 8_X_post_generator.py
Workflow for generating posts for X (formerly Twitter).

### 9_basic_chatbot.py
Basic chatbot with memory persistence using LangGraph's checkpointer.

### 10_fault_tolerance.py
Demonstrates fault tolerance and error handling in LangGraph workflows.

### 10_persistence.py
Shows how to persist workflow state across sessions.

### 13_rag.py
Retrieval-Augmented Generation (RAG) implementation for answering questions based on PDF documents.

### 14_hitl.py
Human-in-the-Loop (HITL) workflow where human approval is required before proceeding.

### 15_subgraph_shared.py
Advanced subgraph patterns with shared state.

### 15_subgraphs.py
Demonstrates using subgraphs within parent graphs for modular workflow design.

### chatbot_with_hitl.py
Complete chatbot application with human-in-the-loop for stock trading decisions.

## How to Run

Each tutorial file can be run independently:

```bash
python <filename>.py
```

For interactive examples like chatbots, follow the on-screen prompts.

Note: Some files may require additional setup (e.g., PDF files for RAG, API keys for external services).

## Key Concepts Covered

- **State Management**: Using TypedDict for graph state
- **Nodes and Edges**: Building workflow graphs
- **LLM Integration**: Connecting LangChain LLMs to workflows
- **Memory and Persistence**: Maintaining conversation history
- **Tool Integration**: Adding custom tools to agents
- **Conditional Logic**: Routing based on conditions
- **Human-in-the-Loop**: Incorporating human decision-making
- **Subgraphs**: Modular workflow composition
- **RAG**: Enhancing LLMs with external knowledge
- **Fault Tolerance**: Handling errors gracefully

## Learning Path

Start with files 0-3 for basics, then progress through the numbered files in order. The advanced topics (RAG, HITL, subgraphs) are covered in the later files.

## Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API](https://platform.openai.com/docs)

## Contributing

Feel free to submit issues or pull requests for improvements to the tutorials.

## License

This project is for educational purposes. Please check individual licenses for dependencies used.