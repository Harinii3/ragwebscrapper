from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=groq_api_key)


def generate_answer(context, query):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",
                "content": "Answer ONLY from the provided context. If the answer is not present, say 'I don't know based on the provided context.'"
            },

            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {query}"
            }

        ]

    )

    return response.choices[0].message.content