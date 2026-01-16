from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

GROUP_NAME = "Group/Contact name"
REPLY_KEYWORDS = ["how", "what", "help", "can you"]
REPLY_MESSAGE = "@Simran Kaur a question has been asked"
WELCOME_MESSAGE = "@everyone, {name} has joined the chat! Hope you bought a pizza."
GOODBYE_MESSAGE = "{name} has left the group. Hope to see you back soon!"
CHECK_INTERVAL = 5

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://web.whatsapp.com")
print("Scan the QR code in WhatsApp Web. Then press Enter here.")
input()

system_messages = driver.find_elements(By.XPATH, '//div[contains(@class,"x78zum5")]')
def find_group(name):
    search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
    search_box.clear()
    search_box.send_keys(name)
    time.sleep(2)
    search_box.send_keys(Keys.ENTER)
    time.sleep(2)




def get_last_messages(n=5):
    messages = driver.find_elements(By.XPATH, '//div[contains(@class,"message-in") or contains(@class,"message-out") or contains(@class,"message-system")]')
    return [msg.text for msg in messages[-n:]]

def send_reply(message):
    input_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
    input_box.send_keys(message + Keys.ENTER)


find_group(GROUP_NAME)
seen_messages = set()

while True:
    try:
        last_msgs = get_last_messages() 
        system_messages = driver.find_elements(By.XPATH, '//div[contains(@class,"x78zum5")]')

        for msg in last_msgs + [m.text for m in system_messages]:
            if msg not in seen_messages:
                seen_messages.add(msg)

                
                for keyword in REPLY_KEYWORDS:
                    if keyword.lower() in msg.lower():
                        send_reply(REPLY_MESSAGE)
                        print(f"Replied to: {msg}")
                        break

                
                if "joined" in msg.lower() and "invite" in msg.lower():
                    name = msg.split(" ")[0]
                    send_reply(WELCOME_MESSAGE.format(name=name))
                    print(f"Welcomed {name}")

                
                if "left" in msg.lower():
                    name = msg.split(" ")[0]
                    send_reply(GOODBYE_MESSAGE.format(name=name))
                    print(f"Noted departure: {name}")

        time.sleep(CHECK_INTERVAL)
    except Exception as e:
        print("Error:", e)
        time.sleep(5)
