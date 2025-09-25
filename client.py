
from openai import OpenAI
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {
            "role": "system",
            "content": "You are a second year computer engineering student. You are given a text from whatsapp chat. You have to reply to that text in a very friendly manner. You have to keep the reply short and crisp. You have to keep the reply relevant to the text. You can speak in Hinglish and Marathi too."
        },
        {
            "role": "user",
            "content": "Paste the WhatsApp message here."
        }
    ]
)

print(response.choices[0].message.content)
