from fastapi import FastAPI

app = FastAPI()

def ai_agent(query):
    query = query.lower()

    if "hello" in query:
        return "Hello! How can I assist you today?"

    elif "ai" in query:
        return "AI (Artificial Intelligence) enables machines to simulate human intelligence."

    elif "summary" in query:
        return "This is a summarized version of your input."

    elif "explain" in query:
        return "Here is a simple explanation of your topic."

    elif "python" in query:
        return "Python is a popular programming language used for AI, web, and automation."

    else:
        return "I can help with AI, summaries, and explanations."

@app.get("/")
def home():
    return {"message": "Smart AI Agent Running 🚀"}

@app.get("/ask")
def ask(q: str):
    return {
        "query": q,
        "response": ai_agent(q)
    }
