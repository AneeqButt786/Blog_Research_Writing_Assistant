# Blog Research and Writing Assistant

## Overview

AI-powered blog research and writing: research topics with web search, generate ideas, and write blog posts with citations.

## Features

- Research Agent with WebSearchTool and blog_post_ideas
- Blog Writer Agent for full posts (title, intro, body, conclusion)
- Streaming responses
- Chainlit chat UI

## Tech Stack

Python 3.12+, OpenAI Agents SDK, Chainlit, WebSearchTool, python-dotenv

## Setup

1. cd Blog_Research_Writing_Assistant
2. pip install -r requirements.txt
3. Copy .env.example to .env and set OPENAI_API_KEY

## Run Commands

chainlit run app.py

## Example Use Cases

1. "What are the latest trends in AI?"
2. "How to use AI to improve productivity?"
3. "Write a blog post about the impact of AI on the future of work"
