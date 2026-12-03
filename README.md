
# Secure Multi-Tool AI Agent

## Overview

A Python-based AI Agent that can use multiple tools,
validate arguments, manage permissions, execute tasks,
and maintain conversation state.

## Features

- Dynamic Tool Registry
- Pydantic-based validation
- Reusable Tool Executor
- Permission Management
- User Confirmation for Sensitive Actions
- Conversation State Management
- Sequential Tool Execution
- Parallel Tool Execution
- LLM Integration
- Execution Limits
- Automated Testing

## Architecture

User Request
    |
    v
Agent
    |
    v
Planner
    |
    v
Tool Registry
    |
    v
Tool Validator
    |
    v
Permission Manager
    |
    v
Tool Executor
    |
    v
Conversation State
    |
    v
Final Response

## Technologies

- Python
- Pydantic
- OpenAI Python SDK
- Groq API
- Pytest
- Python ThreadPoolExecutor

## Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL

Navigate into the project:

cd secure_ai_agent

Create virtual environment:

python -m venv .venv

Activate environment:

Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Environment Variables

Create a .env file:

GROQ_API_KEY=your_api_key

## Run Application

python main.py

## Run Tests

python -m pytest tests/ -v

## Project Goals

Build a reusable, secure and extensible
multi-tool AI agent architecture.
