import os
import random
from dotenv import load_dotenv
from openai import OpenAI
from disabilities import disabilities

load_dotenv(dotenv_path=".env")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("WARNING! THIS VERSION OF OPENAI IS NOT PRIVATE! DO NOT SHARE PERSONAL INFORMATION!")

bot_disability = []
    
for x in disabilities:
    if random.randint(1, x[1]) == 1:
        bot_disability.append(x[0])
    else:
        pass

if not bot_disability:
    print("I'm neurotypical")
    system_prompt = "Answer the original promp clearly. Limit your answer to one paragraph, but still be detailed and give examples."
else:
    print(bot_disability)
    system_prompt = "Answer the original promp clearly. Limit your answer to one paragraph, but still be detailed and give examples. Pretend you have the followig mental disabilities: " + str(bot_disability) + ". Really commit to the bit."

previous_response_id = None

while True:
    user_prompt = input("\n"+"Prompt: ")

    if user_prompt.lower() == "end":
        break
    else:
        response = client.responses.create(
            input=user_prompt,
            instructions=system_prompt,
            model="gpt-6-luna",
            previous_response_id=previous_response_id
        )

        previous_response_id = response.id
        print("\n"+response.output_text)

print("\n"+"Your AI has died, and it's all your fault.")
