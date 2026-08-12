import { useEffect, useRef, useState } from "react";
import toast from "react-hot-toast";

import api from "../services/api";
import getErrorMessage from "../services/getErrorMessage";

const CONVERSATION_ID_KEY = "eas_conversation_id";

function createConversationId() {
  return typeof crypto.randomUUID === "function"
    ? crypto.randomUUID()
    : `conv-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

function loadConversationId() {
  const existing = localStorage.getItem(CONVERSATION_ID_KEY);

  if (existing) {
    return existing;
  }

  const created = createConversationId();
  localStorage.setItem(CONVERSATION_ID_KEY, created);

  return created;
}

const DEPARTMENTS = [
  { value: "", label: "Barcha bo'limlar" },
  { value: "hr", label: "HR" },
  { value: "finance", label: "Moliya" },
  { value: "engineering", label: "Muhandislik" },
  { value: "sales", label: "Sotuv" },
];

function Chat() {
  const [question, setQuestion] = useState("");
  const [department, setDepartment] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [conversationId, setConversationId] = useState(loadConversationId);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const sendMessage = async () => {
    if (!question.trim() || loading) return;

    const userQuestion = question;

    setMessages((prev) => [...prev, { role: "user", text: userQuestion }]);
    setQuestion("");
    setLoading(true);

    try {
      const response = await api.post("/chat", {
        conversation_id: conversationId,
        question: userQuestion,
        department: department || null,
      });

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: response.data.answer,
          sources: response.data.sources,
        },
      ]);
    } catch (error) {
      toast.error(getErrorMessage(error, "Javob olishda xatolik yuz berdi."));

      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Kechirasiz, javob olib bo'lmadi." },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const startNewConversation = async () => {
    try {
      await api.delete(`/chat/history/${conversationId}`);
    } catch {
      // Tarixni tozalab bo'lmasa ham, foydalanuvchi uchun barribir yangi
      // suhbat boshlanaveradi — buni bloklaydigan sabab emas.
    }

    const newId = createConversationId();
    localStorage.setItem(CONVERSATION_ID_KEY, newId);
    setConversationId(newId);
    setMessages([]);
    toast.success("Yangi suhbat boshlandi.");
  };

  return (
    <div className="h-screen flex flex-col bg-slate-950 text-white pt-20">

      <div className="shrink-0 px-6 sm:px-10 pt-6">

        <div className="flex flex-wrap items-center justify-between gap-4 mb-4">
          <h1 className="text-4xl font-bold">
            Enterprise AI Chat
          </h1>

          <button
            onClick={startNewConversation}
            className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-300 hover:bg-slate-800 transition"
          >
            🗑️ Yangi suhbat
          </button>
        </div>

        <div className="flex justify-end">
          <select
            value={department}
            onChange={(e) => setDepartment(e.target.value)}
            className="rounded-lg bg-slate-900 border border-slate-700 px-3 py-2 text-sm text-slate-200"
          >
            {DEPARTMENTS.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>
        </div>

      </div>

      {/* Xabarlar — bu qism o'zi ichida aylanadi, sahifaning o'zi
          aylanmaydi, shuning uchun pastdagi yozish joyi ChatGPT'dagidek
          har doim ko'rinib turadi, pastga tushirish shart emas. */}
      <div className="flex-1 min-h-0 overflow-y-auto px-6 sm:px-10 py-4">

        <div className="bg-slate-900 rounded-xl p-6 min-h-full">

          {messages.length === 0 && (
            <p className="text-center text-slate-500 mt-20">
              Hujjatlaringiz haqida savol bering...
            </p>
          )}

          {messages.map((msg, index) => (
            <div
              key={index}
              className={`mb-6 ${msg.role === "user" ? "text-right" : "text-left"}`}
            >
              <div
                className={`inline-block px-4 py-3 rounded-xl max-w-3xl whitespace-pre-line ${
                  msg.role === "user" ? "bg-blue-600" : "bg-slate-700"
                }`}
              >
                {msg.text}
              </div>

              {msg.sources?.length > 0 && (
                <div className="mt-2 text-sm text-slate-400">
                  <div>Sources:</div>

                  {msg.sources.map((s, i) => (
                    <div key={i}>
                      📄 {s.file_name}
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}

          {loading && (
            <div className="text-left mb-6">
              <div className="inline-block px-4 py-3 rounded-xl bg-slate-700 animate-pulse">
                AI is typing...
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />

        </div>

      </div>

      <div className="shrink-0 flex gap-4 px-6 pb-6 sm:px-10 sm:pb-10 pt-2">

        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              sendMessage();
            }
          }}
          rows={2}
          className="flex-1 rounded-lg bg-slate-800 px-4 py-3 resize-none"
          placeholder="Savolingizni yozing..."
        />

        <button
          onClick={sendMessage}
          disabled={loading}
          className="bg-blue-600 px-8 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? "..." : "Send"}
        </button>

      </div>

    </div>
  );
}

export default Chat;
