import pyautogui
import time
import pyperclip
from openai import OpenAI

client = OpenAI(
    api_key=""  # replace with your API key
)

def is_last_message_from_sender(chat_text, your_name="You:"):

    lines = [line.strip() for line in chat_text.split('\n') if line.strip()]
    if not lines:
        return False
    last_line = lines[-1]
    return not last_line.startswith(your_name)

time.sleep(3)

icon_x, icon_y = 992, 1043 
pyautogui.moveTo(icon_x, icon_y, duration=0.5)
pyautogui.click()
time.sleep(1)

start_x, start_y = 736, 200 
end_x, end_y = 1875, 920  

pyautogui.moveTo(start_x, start_y, duration=0.5)
pyautogui.mouseDown()
pyautogui.moveTo(end_x, end_y, duration=0.5)
pyautogui.mouseUp()
time.sleep(0.5)

pyautogui.hotkey('ctrl', 'c')
time.sleep(2)  
pyautogui.click(800, 300)

text = pyperclip.paste()
print(text)
if is_last_message_from_sender(text, your_name="You:"):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[

             {
            "role": "system",
            "content": "You are a second year computer engineering student. You are given a text from whatsapp chat. You have to reply to that text in a very friendly manner. You have to keep the reply short and crisp. You have to keep the reply relevant to the text. You can speak in Hinglish and Marathi too."
             },
             {
            "role": "user",
            "content": text
             }
                ]
    )

    reply = response.choices[0].message.content
    print(reply)

    pyautogui.click(832, 969)
    time.sleep(0.5)

    pyperclip.copy(reply)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.2)

    pyautogui.press('enter')

else:
    print("Last message is from you. No reply needed.")


