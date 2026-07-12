import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    api_key = os.getenv("GOOGLE_API_KEY"),
    temperature=0,
)

# from dotenv import load_dotenv
# import os

# load_dotenv(override=True)

# api_key = os.getenv("GOOGLE_API_KEY")

# print("Loaded key prefix:", api_key[:12])
# print("Key length:", len(api_key))

# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv(override=True)

# api_key = os.getenv("GOOGLE_API_KEY")

# raise Exception(f"API KEY = {api_key[:12]}")
# print("Running file:", __file__)

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=api_key,
#     temperature=0,
# )