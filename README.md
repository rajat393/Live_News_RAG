# Live News RAG

This project fetches the latest news from BBC RSS feeds and uses OpenAI GPT-3.5 to summarize them.

## Features
- Fetch latest news articles automatically
- Summarize news in 2 sentences
- Uses OpenAI API securely with environment variable
- Ready for Live News RAG pipeline and further enhancements

## Setup
1. Clone the repository
2. Create a virtual environment: `python3 -m venv pathway_env`
3. Activate it: `source pathway_env/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set your OpenAI API key:
```bash
export OPENAI_API_KEY="your_key_here"
