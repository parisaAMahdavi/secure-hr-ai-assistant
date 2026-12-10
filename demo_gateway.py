import os 
from openai import OpenAI

client = OpenAI(
    base_url= "http://127.0.0.1:4000/v1",
    api_key=os.environ["LITELLM_MASTER_KEY"]
    )
response = client.chat.completions.create(
    model="hr_assistant",
    messages=[
        {"role": "system", "content": "You are an hr assistant."},
        {"role": "user", "content": "what is role-based access control?"},
    ],
        temperature=0
    )   
print(response.choices[0].message.content)
print("\nToken usage:")
print(response.usage)
