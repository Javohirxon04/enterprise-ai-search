from fastapi import APIRouter, HTTPException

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

STOPWORDS = {
    "kim", "haqida", "ma'lumot", "malumot", "bu", "u", "uning",
    "shu", "o'sha", "bormi", "nima", "qanday", "qayerda", "qachon",
    "kerak", "va", "yoki",
    "who", "tell", "about", "is", "are", "the", "a", "an", "me",
    "of", "in", "on", "at", "to", "for", "and", "or", "what",
    "where", "when", "how", "please", "info", "information",
}


def extract_keywords(text):
    return [
        word.strip("?.,!'\"")
        for word in text.lower().replace("-", " ").split()
        if word.strip("?.,!'\"") not in STOPWORDS
        and len(word.strip("?.,!'\"")) > 1
    ]


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.question or not request.question.strip():
        raise HTTPException(status_code=400, detail="Savol bo'sh bo'lishi mumkin emas.")

    try:
        history = memory.get_history(request.conversation_id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    print("\n========== HISTORY ==========")
    print(history)
    print("=============================\n")

    # Faqat SO'NGGI foydalanuvchi savolining kalit so'zlarini olib kelamiz (butun
    # tarixni emas) — aks holda suhbat davom etgani sayin eski mavzu (masalan
    # "Surayyo") yangi mavzuga ("Dilnoza") o'tilganda ham so'rovga aralashib,
    # noto'g'ri natijaga olib kelaveradi.
    previous_user_messages = [m for m in history if m["role"] == "user"]

    history_keywords = (
        extract_keywords(previous_user_messages[-1]["content"])
        if previous_user_messages
        else []
    )

    question_keywords = extract_keywords(request.question)

    # Faqat kalit so'zlardan (umumiy/yordamchi so'zlarsiz) qidiruv so'rovi tuzamiz —
    # shunda oldingi savoldagi ism/atama ("Surayyo") keyingi "uning telefon raqami?"
    # kabi olmoshli savollarda ham "telefon", "raqami" kabi HAR bir yozuvda
    # uchraydigan umumiy so'zlar orasida yo'qolib qolmaydi.
    search_query = " ".join(history_keywords + question_keywords).strip()

    if not search_query:
        search_query = request.question

    print("\n========== SEARCH QUERY ==========")
    print(search_query)
    print("==================================")

    try:
        vector = embedding.embed(search_query)

        results = search.search(
            query_vector=vector,
            query_text=search_query,
            limit=20,
            department=request.department,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Qidiruvda kutilmagan xatolik yuz berdi: {e}")

    results = results[:3]

    print("\n========== RETRIEVED DOCUMENTS ==========")

    for r in results:
        print("Score:", r.score)
        print(r.payload["content"])
        print("----------------------------------------")

    print("=========================================\n")

    if not results:
        return ChatResponse(
            answer="No relevant documents found.",
            sources=[]
        )

    context = "\n\n".join(
        result.payload["content"]
        for result in results
    )

    print("\n========== CONTEXT ==========")
    print(context)
    print("=============================\n")

    try:
        answer = llm.generate(
            question=request.question,
            context=context,
            history=history,
        )
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI javob generatsiyasida kutilmagan xatolik yuz berdi: {e}")

    try:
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
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    print("\n========== UPDATED HISTORY ==========")
    print(memory.get_history(request.conversation_id))
    print("=====================================\n")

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

    try:
        history = memory.get_history(conversation_id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "conversation_id": conversation_id,
        "history": history
    }


@router.delete("/chat/history/{conversation_id}")
def clear_chat_history(conversation_id: str):

    try:
        memory.clear(conversation_id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "message": "Conversation history cleared."
    }