import requests
import json
from pystyle import Center, Colorate, Colors, Anime
from colorama import Fore
import os

os.system('cls')
print(Colorate.Horizontal(Colors.yellow_to_red,"""
 /$$   /$$  /$$$$$$  /$$$$$$$$ /$$$$$$  /$$$$$$  /$$$$$$$$
| $$$ | $$ /$$__  $$| $$_____/|_  $$_/ /$$__  $$| $$_____/
| $$$$| $$| $$  \ $$| $$        | $$  | $$  \__/| $$
| $$ $$ $$| $$  | $$| $$$$$     | $$  | $$      | $$$$$
| $$  $$$$| $$  | $$| $$__/     | $$  | $$      | $$__/
| $$\  $$$| $$  | $$| $$        | $$  | $$    $$| $$
| $$ \  $$|  $$$$$$/| $$       /$$$$$$|  $$$$$$/| $$$$$$$$
|__/  \__/ \______/ |__/      |______/ \______/ |________/

                ┏━━━━━━━━━━━━━━━━━━━━━┓
                ┃  Author : k2s       ┃
                ┗━━━━━━━━━━━━━━━━━━━━━┛
                          
"""))
def search_email(email):
    url = "https://breach.vip/api/search"
    payload = {
        "term": email,
        "fields": ["email"]
    }
    headers = {
        "Content-Type": "application/json"
    }
    
    response = requests.post(url, data=json.dumps(payload), headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None


email = input("Enter the email address to search for: ").strip()
if email:
    print(f"Email search: {email}")
    result = search_email(email)
    if result:
        print(json.dumps(result, indent=4))
else:
    print("No email entered.")

input(Fore.RED + "Press Enter to exit...")