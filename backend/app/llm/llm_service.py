# import os

# from dotenv import load_dotenv
# from groq import Groq

# load_dotenv()


# class LLMService:

#     def __init__(self):
#         api_key = os.getenv("GROQ_API_KEY")

#         if not api_key:
#             raise ValueError("GROQ_API_KEY not found")

#         self.client = Groq(api_key=api_key)

#     def generate(
#         self,
#         question: str,
#         context: str,
#         history: list = None,
#     ):

#         if history is None:
#             history = []

#         messages = [
#             {
#                 "role": "system",
#                 "content": """
# Sen Enterprise AI Search yordamchisisan.

# Qoidalar:

# 1. Har doim FAQAT O'ZBEK tilida javob ber.

# 2. Javobni FAQAT quyidagi Context ichidagi ma'lumotlardan ol.

# 3. Hech qachon o'zingdan ma'lumot to'qima.

# 4. Agar ma'lumot Context ichida bo'lmasa quyidagini yoz:

# "Hujjatlarda bu haqda ma'lumot topilmadi."

# 5. Agar foydalanuvchi:
# - uning
# - u
# - o'sha
# - shu odam
# - bu xodim

# kabi so'zlarni ishlatsa, Conversation History orqali kim nazarda tutilganini aniqla.

# 6. Javobni qisqa va aniq yoz.

# 7. Ingliz tilida javob bermagin.

# 8. Contextdagi ism, telefon, email, lavozim, bo'lim, maosh va boshqa ma'lumotlarni aynan yoz.

# 9. Agar foydalanuvchi salomlashsa yoki oddiy gap yozsa ham o'zbekcha javob ber.
# """
#             }
#         ]

#         messages.extend(history)

#         messages.append(
#             {
#                 "role": "user",
#                 "content": f"""
# Conversation History:

# {history}

# Context:

# {context}

# Savol:

# {question}
# """
#             }
#         )

#         response = self.client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=messages,
#             temperature=0,
#         )

#         return response.choices[0].message.content.strip()
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

class LLMService:

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY topilmadi. .env faylini tekshiring.")

        self.client = Groq(api_key=api_key)

    def generate(self, question, context, history=None):

        if history is None:
            history = []

        messages = [
            {
                "role": "system",
                "content": """
Siz Enterprise AI Search yordamchisiz.

QOIDALAR:

1. Faqat Context ichidagi ma'lumotlardan foydalaning.
2. Hech qachon "bilmayman" demang agar javob Context ichida bo'lsa.
3. Agar Context ichida xodim haqida ma'lumot bo'lsa, hammasini yozing.
4. Javobni foydalanuvchi qaysi tilda so'rasa o'sha tilda yozing.
5. Agar Context ichida javob bo'lmasa:

Hujjatlarda bu haqda ma'lumot topilmadi.
"""
            }
        ]

        messages.extend(history)

        messages.append(
            {
                "role": "user",
                "content": f"""
Context:

{context}

Question:

{question}

Answer ONLY from Context.
"""
            }
        )

        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0,
            )
        except Exception as e:
            raise ConnectionError(f"Groq AI xizmatidan javob olishda xatolik yuz berdi: {e}")

        return response.choices[0].message.content.strip()