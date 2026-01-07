from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from llm.gemini_client import generate_response
from rag.retriever import RAGRetriever
from memory.chat_memory import ChatMemory

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # demo only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag = RAGRetriever("gym_kb.txt")
memory = ChatMemory(max_turns=6)   # 👈 ADD MEMORY

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    user_message = request.message

    # 1️⃣ Retrieve gym knowledge
    context = rag.retrieve(user_message)

    # 2️⃣ Get conversation memory
    history = memory.get()

    # 3️⃣ Generate reply (memory + RAG)
    reply = generate_response(
        user_message=user_message,
        memory=history,
        context=context
    )

    # 4️⃣ Save conversation
    memory.add(user_message, reply)

    return {"reply": reply}
