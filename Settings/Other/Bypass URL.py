import urllib.parse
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
def encoder_url():
    url = input("URL: ").strip()

    if url.startswith("https://"):
        prefix = "https://"
        rest = url[len(prefix):]
    else:
        print("You dont have in link :'https://'")
        return

    encoded_rest = ''
    for char in rest:
        if char.isalnum():
            encoded_rest += f'%{ord(char):02x}'
        else:
            encoded_rest += char

    encoded_url = prefix + encoded_rest

    print("\nURL encodée :")
    print(encoded_url)

encoder_url()
input("Press Enter to exit...")
