import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv(""),
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

def generate_post(data):

    prompt = f"""
You are a LinkedIn expert content writer.

Blog Title: {data['title']}
Blog Content: {data['content']}

Generate:
- Viral Hook
- Professional LinkedIn Post
- Key Takeaways
- 10 Hashtags
- CTA

Make it engaging and professional.
"""

    return llm.invoke(prompt).content