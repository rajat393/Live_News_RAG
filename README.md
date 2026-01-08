📰 Live News RAG (Retrieval-Augmented Generation)

Live News RAG is a Python-based project that fetches real-time news articles from the web and uses Retrieval-Augmented Generation (RAG) with an LLM to summarize and answer questions about the news. The goal is to combine live data ingestion with AI-powered understanding.

🚀 Features
🔴 Fetches latest news articles from live sources (BBC News)
🧠 Uses LLM-based summarization
🔎 Implements RAG-style workflow (retrieve → generate)
⚡ Simple, lightweight, and beginner-friendly
🧪 Easily extendable to real-time streaming using Pathway

🛠 Tech Stack
Python 3.10+
Pathway – data streaming & processing
Newspaper3k – article extraction
OpenAI API – LLM-based summarization
Git & GitHub – version control

📂 Project Structure
Live_News_RAG/
│
├── live_news_rag.py      # Main script for fetching & summarizing news
├── test_pathway.py      # Pathway testing script
├── README.md            # Project documentation
└── .gitignore           # Ignored files & environments

⚙️ How It Works
Fetches a live news article from a trusted source (BBC)
Extracts the article content
Sends the content to an LLM with a prompt
Generates a concise summary or answer
Displays the result in the terminal

▶️ How to Run Locally
1️⃣ Clone the Repository
git clone git@github.com:rajat393/Live_News_RAG.git
cd Live_News_RAG

2️⃣ Create Virtual Environment
python3 -m venv pathway_env
source pathway_env/bin/activate

3️⃣ Install Dependencies
pip install pathway newspaper3k openai pandas

4️⃣ Set Your OpenAI API Key
export OPENAI_API_KEY="your_api_key_here"
(Never hardcode API keys in production)

5️⃣ Run the Project
python live_news_rag.py

🧠 Example Output
📰 Latest BBC News
Title: US immigration agent fatally shoots woman in Minneapolis

Summary:
The incident has sparked controversy as officials disagree on the circumstances,
with national and local leaders offering conflicting statements.

🔮 Future Improvements
🌐 Add multiple news sources
📡 Real-time streaming with Pathway
🖥 Web UI using Streamlit or React
🧠 Vector database integration (FAISS / Pinecone)

📊 News categorization & sentiment analysis

👨‍💻 Author

Rajat Naik
BTech CSE | AI & Full Stack Enthusiast
GitHub: @rajat393

Give it a star ⭐ and feel free to fork or contribute!
