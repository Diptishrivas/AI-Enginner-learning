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



prompt1= "Hi"
prompt2="Explain time travel in detail under 100 token"
prompt3="write essay on machine learning"

prompts= [prompt1,prompt2,prompt3]
for prompt in prompts:
    message={
        "role": role,
        "content": prompt
    }

    messages=[message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=5000)
    usage=response.usage
    print(f"Prompt: {prompt} ---> your tokens:{usage.prompt_tokens} completion_token: { usage.completion_tokens} token token:{usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")

# prompt="Do you know Dipti shrivas"

# message = {
#     "role": role,
#     "content": prompt
# }



# print(response)


# print("############################################")

# answer=response.choices[0].message.content
# print(answer)
