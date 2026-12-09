import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key kaha hai bhai")

# make client 
client=Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"
role="user"
prompt="suggest some name for my clothing store , give in one line"

#System new Add
message_system={
    "role":"system",
    "content":"you are a helper who help for finding some best name as per user need"
}
#message me role and system 
message={
    "role":role,
    "content":prompt
}

messages=[message_system,message]

#temprature by default 0 hota hai  [0,2] , new parameter add
response=client.chat.completions.create(model=model,messages=messages, temperature=1)
# print(response)

print("-------------------------------------------")
ans=response.choices[0].message.content
print(ans)