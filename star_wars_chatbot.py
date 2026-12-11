import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(dotenv_path=".env")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("WARNING! THIS VERSION OF OPENAI IS NOT PRIVATE! DO NOT SHARE PERSONAL INFORMATION!")

user_prompt = input("Prompt: ")
character_instructions = "What star wars character would best answer the question? Do not explain your answer, just tell me the name of the character."

character = client.responses.create(
    input=user_prompt,
    instructions=character_instructions,
    model="gpt-6-luna"
)

system_prompt = "Answer the original promp clearly. Limit your answer to one paragraph, but still be detailed and give examples. Pretend you are " + str(character) + "; really commit to the bit."

response = client.responses.create(
    input=user_prompt,
    instructions=system_prompt,
    model="gpt-6-luna"
)

print(character.output_text+":")
print(response.output_text)