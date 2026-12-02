import os
import sys

# Console UTF-8 : les bannieres utilisent des caracteres speciaux (Windows cp1252)
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

from colorama import Fore, init
from pystyle import Colorate, Colors

init(autoreset=True)
os.system("cls")

print(Colorate.Horizontal(Colors.yellow_to_red, """
 /$$   /$$  /$$$$$$  /$$$$$$$$ /$$$$$$  /$$$$$$  /$$$$$$$$
| $$$ | $$ /$$__  $$| $$_____/|_  $$_/ /$$__  $$| $$_____/
| $$$$| $$| $$  \\ $$| $$        | $$  | $$  \\__/| $$
| $$ $$ $$| $$  | $$| $$$$$     | $$  | $$      | $$$$$
| $$  $$$$| $$  | $$| $$__/     | $$  | $$      | $$__/
| $$\\  $$$| $$  | $$| $$        | $$  | $$    $$| $$
| $$ \\  $$|  $$$$$$/| $$       /$$$$$$|  $$$$$$/| $$$$$$$$
|__/  \\__/ \\______/ |__/      |______/ \\______/ |________/

                ┏━━━━━━━━━━━━━━━━━━━━━┓
                ┃  Author : k2s       ┃
                ┗━━━━━━━━━━━━━━━━━━━━━┛
"""))

print(Fore.YELLOW + "\n  Nofice - Cybersecurity Automation & Intelligence Tool")
print(Fore.WHITE + "  Version    : 1.0 Beta")
print(Fore.WHITE + "  Author     : k2s")
print(Fore.WHITE + "  GitHub     : https://github.com/nofice-Fr/nofice-tools")
print(Fore.WHITE + "  Menu       : 3 pages / 120 outils")
print(Fore.WHITE + "  Licence    : GNU General Public License v3")
print(Fore.RED + "\n  Usage strictement educatif : uniquement sur tes propres systemes")
print(Fore.RED + "  ou avec une autorisation ecrite. Toute utilisation illegale est interdite.")
print(Fore.RED + "  Les developpeurs ne sont pas responsables d'un mauvais usage.\n")

input(Fore.YELLOW + "  [?] Appuie sur Entree pour revenir au menu...")
