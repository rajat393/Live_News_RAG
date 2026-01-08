import feedparser
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

rss_url = "http://feeds.bbci.co.uk/news/world/rss.xml"
feed = feedparser.parse(rss_url)

entry = feed.entries[0]
title = entry.title
summary = entry.summary

print("\n📰 Latest BBC News")
print("Title:", title)
print("\nContent:\n", summary)

question = "Summarize this news in 2 sentences."

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": summary + "\n\nQuestion: " + question}
    ]
)

print("\n🤖 GPT Answer:\n")
print(completion.choices[0].message.content)
