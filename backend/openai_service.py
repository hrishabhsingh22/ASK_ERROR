import os

from groq import Groq

from dotenv import load_dotenv


# Load environment variables
load_dotenv()


# Create Groq client
client = Groq(

    api_key=os.getenv("GROQ_API_KEY")

)


def analyze_error_with_ai(prompt):

    try:

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[

                {

                    "role":"system",

                    "content":"You are an expert software engineer. Explain programming errors clearly."

                },

                {

                    "role":"user",

                    "content":prompt

                }

            ]

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI service error: {str(e)}"