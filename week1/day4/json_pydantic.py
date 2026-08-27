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





# structure it
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str


schema=Ticket.model_json_schema()

response_format={
    "type": "json_object"

}

System_prompt=f"""
Extract the personal information from the ticket strictly based on this schema and give a json output
{schema}
"""
message_system={
    "role": "system",
    "content": System_prompt
}



text="hello my name is Dipti . i have an iphon whisch is not woring at all my address is abc@gmail.com my contact number is 8957543434"
prompt=f"""
this is a customer ticket. please extract the personal information from this.
{text}
"""

 

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, response_format = response_format)



print("############################################")

answer=response.choices[0].message.content
print(answer)



# isko padhte kese hain
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)















