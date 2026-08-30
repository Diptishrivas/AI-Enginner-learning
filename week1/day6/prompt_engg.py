import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key= os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"

def llm_ans(prompt):
    message={

    "role":"user",
    "content":prompt
    }
    messages=[message]
    response=client.chat.completions.create(model=model, messages=messages)
    ans=response.choices[0].message.content
    return ans

bad_prompt="""
# Role
your are a support assistant at mobile/laptop!
# category
you have classigy this issue in category
# CONSTRAINTS
you have to classify the issue in three categories namely billing,technical,return.
# output formate 
pls exaplin in one word
# EXAMPLE
for instance user says he wants a refund then the category is return
# FALLBACK
If the issue is unrelated to any of categories mention in constraints  then the answer should be other
this is a user complaint
my marriage is broke
classify this
"""

print(llm_ans(bad_prompt))