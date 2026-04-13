from app.services.embedding import model
from app.services.vector_store import search, load_index
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Debug (remove later)
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("❌ GROQ_API_KEY not found. Check your .env file")

# Load FAISS index
load_index()

# Initialize client
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


def generate_answer(query, context):
    try:
        prompt = f"""
        Answer using only the context.

        Context:
        {context}

        Question: {query}
        Answer:
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        print("LLM Error:", str(e))
        return "Error generating answer"


def answer_query(query):
    query_embedding = model.encode([query])
    context_chunks = search(query_embedding)

    # 🔥 IMPORTANT: convert list → string
    context = " ".join(context_chunks[:2])

    return generate_answer(query, context)