import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("Api Error")


client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
role="user"

prompt="suggest a name for my food company"


message_system={
    "role":"system",
    "content":"you are a brand manger who suggest name for my foof company name should in one word suggest on word only"
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, temperature=2)
print(response)


# print("############################################")

# answer=response.choices[0].message.content
# print(answer)
