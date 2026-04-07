import os

from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(

    api_key=os.getenv("OPENAI_API_KEY")

)

def analyze_error_with_ai(prompt):

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {

                "role":"system",

                "content":"You are an expert software engineer"

            },

            {

                "role":"user",

                "content":prompt

            }

        ],

        temperature=0.3

    )

    return response.choices[0].message.content