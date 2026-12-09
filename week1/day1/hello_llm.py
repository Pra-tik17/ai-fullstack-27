import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
# fetch API
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key kaha hai bhai")

# make client 
client=Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"
role="user"
prompt="Do you know Padho with Pratyush"

#make message 
message={
    "role":role,
    "content":prompt
}

#messages ka array
messages=[message]

response=client.chat.completions.create(model=model,messages=messages)
print(response)

print("-------------------------------------------")
ans=response.choices[0].message.content
print(ans)