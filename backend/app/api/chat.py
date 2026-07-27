from fastapi import APIRouter

from backend.app.schemas.chat import ChatRequest, ChatResponse, Source
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.search_service import SearchService
from backend.app.llm.llm_service import LLMService
from backend.app.services.conversation_memory import ConversationMemory

router = APIRouter()

embedding = EmbeddingService()
search = SearchService()
llm = LLMService()
memory = ConversationMemory()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    # 1. Oldingi suhbat tarixini olish
    history = memory.get_history(request.conversation_id)

    print("\n========== HISTORY ==========")
    print(history)
    print("=============================\n")

    # 2. History + current question bilan search query yaratish
    history_text = ""

    for message in history:
        if message["role"] == "user":
            history_text += message["content"] + "\n"

    search_query = history_text + request.question

    print("========== SEARCH QUERY ==========")
    print(search_query)
    print("==================================")

    # 3. Embedding yaratish
    vector = embedding.embed(search_query)

    # 4. Top-3 hujjatni qidirish
    results = search.search(
        query_vector=vector,
        limit=3,
    )

    if not results:
        return ChatResponse(
            answer="No relevant documents found.",
            sources=[]
        )

    # 5. Top-3 contextni birlashtirish
    context = "\n\n".join(
        result.payload["content"]
        for result in results
    )

    # 6. LLM javobini olish
    answer = llm.generate(
        question=request.question,
        context=context,
        history=history,
    )

    # 7. Memoryga saqlash
    memory.add_message(
        request.conversation_id,
        "user",
        request.question,
    )

    memory.add_message(
        request.conversation_id,
        "assistant",
        answer,
    )

    print("\n========== UPDATED HISTORY ==========")
    print(memory.get_history(request.conversation_id))
    print("=====================================\n")

    # 8. Source va Score bilan javob qaytarish
    return ChatResponse(
        answer=answer,
        sources=[
            Source(
                file_name=result.payload["metadata"]["file_name"],
                chunk_id=result.payload.get("chunk_id", 1),
                score=round(result.score, 4),
            )
            for result in results
        ]
    )


@router.get("/chat/history/{conversation_id}")
def get_chat_history(conversation_id: str):

    return {
        "conversation_id": conversation_id,
        "history": memory.get_history(conversation_id)
    }


@router.delete("/chat/history/{conversation_id}")
def clear_chat_history(conversation_id: str):

    memory.clear(conversation_id)

    return {
        "message": "Conversation history cleared."
    }