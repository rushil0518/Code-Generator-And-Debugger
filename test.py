# from google import genai

# client = genai.Client(
#     api_key="AQ.Ab8RN6KqXF4NDFGpfIzk0_4Kd6N45Po2RtS-NHxoRlP8xuTdxg"
# )

# response = client.models.generate_content(
#     model="gemini-2.5-flash-lite",
#     contents="Say hello",
# )

# print(response.text)

from google import genai

client = genai.Client(api_key="AQ.Ab8RN6KqXF4NDFGpfIzk0_4Kd6N45Po2RtS-NHxoRlP8xuTdxg")

for model in client.models.list():
    print(model.name)