# Copyright (c) 2026 k2s
# See the file 'LICENSE' for copying permission
# ----------------------------------------------------------------------------------------------------------------------------------------------------------|
# EN: 
#     - Do not touch or modify the code below. If there is an error, please contact the owner, but under no circumstances should you touch the code.
#     - Do not resell this tool, do not credit it to yours.
# FR: 
#     - Ne pas toucher ni modifier le code ci-dessous. En cas d'erreur, veuillez contacter le propriétaire, mais en aucun cas vous ne devez toucher au code.
#     - Ne revendez pas ce tool, ne le créditez pas au vôtre.

import os
import sys

# Console UTF-8 : les bannieres utilisent des caracteres speciaux (Windows cp1252)
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

import colorama
from pystyle import Center, Colorate, Colors, Anime
import subprocess
from colorama import Fore
import time

import random
import shutil

# --- Intro : pluie de billets puis ouverture du panel NOFICE -------------------

NOFICE_LOGO = r"""
 /$$   /$$  /$$$$$$  /$$$$$$$$ /$$$$$$  /$$$$$$  /$$$$$$$$
| $$$ | $$ /$$__  $$| $$_____/|_  $$_/ /$$__  $$| $$_____/
| $$$$| $$| $$  \ $$| $$        | $$  | $$  \__/| $$
| $$ $$ $$| $$  | $$| $$$$$     | $$  | $$      | $$$$$
| $$  $$$$| $$  | $$| $$__/     | $$  | $$      | $$__/
| $$\  $$$| $$  | $$| $$        | $$  | $$    $$| $$
| $$ \  $$|  $$$$$$/| $$       /$$$$$$|  $$$$$$/| $$$$$$$$
|__/  \__/ \______/ |__/      |______/ \______/ |________/
"""


def _clear():
    os.system("cls")


def _terminal_size():
    """Taille reelle du terminal (COLUMNS/LINES respectes), avec repli sur 100x30."""
    try:
        size = shutil.get_terminal_size()
    except OSError:
        size = os.terminal_size((100, 30))
    return int(size.columns), int(size.lines)


def _skip_requested():
    """Vrai si une touche est dispo : on la consomme pour la sauter l'intro."""
    if os.name == "nt":
        try:
            import msvcrt
            if not msvcrt.kbhit():
                return False
            key = msvcrt.getwch()
            if key in ("\x00", "\xe0"):
                msvcrt.getwch()
            return True
        except Exception:
            return False
    try:
        import select
        if select.select([sys.stdin], [], [], 0)[0]:
            sys.stdin.read(1)
            return True
    except Exception:
        pass
    return False


def _money_rain(cols, rows, delay=0.045):
    """Pluie de billets pleine largeur et pleine hauteur, colonnes bien droites."""
    width = max(10, cols - 1)
    height = max(6, rows - 2)
    glyphs = "$€£¥¢"
    tops = [random.randint(-height, 0) for _ in range(width)]
    speeds = [1 if x % 3 else 2 for x in range(width)]
    trails = [2 + (x % 3) for x in range(width)]
    for _ in range(18):
        if _skip_requested():
            return True
        grid = [[" "] * width for _ in range(height)]
        for x in range(width):
            glyph = glyphs[x % len(glyphs)]
            for step in range(trails[x] + 1):
                y = tops[x] - step
                if 0 <= y < height:
                    grid[y][x] = glyph if step < trails[x] else "."
            tops[x] += speeds[x]
            if tops[x] - trails[x] > height:
                tops[x] = random.randint(-trails[x] - 2, 0)
        _clear()
        print(Colorate.Horizontal(Colors.yellow_to_red, "\n".join("".join(r) for r in grid)))
        time.sleep(delay)
    return False


def _panel_open(cols, rows, delay=0.09):
    """Le panel s'ouvre sous le grand NOFICE jusqu'a occuper tout le terminal."""
    logo = NOFICE_LOGO.strip("\n").split("\n")
    logo_width = max(len(line) for line in logo)
    if cols < logo_width + 2:
        logo = ["N O F I C E"]
        logo_width = len(logo[0])

    target_w = max(10, min(cols - 2, 200))
    target_h = max(3, rows - len(logo) - 3)
    steps = 5
    for step in range(1, steps + 1):
        if _skip_requested():
            return True
        w = min(target_w, max(10, target_w * step // steps))
        h = min(target_h, max(3, target_h * step // steps))
        inner = w - 2
        content = h - 2
        middle = content // 2
        lines = ["┌" + "─" * inner + "┐"]
        for row in range(content):
            if row == middle:
                text = "N O F I C E   T O O L S" if inner >= 23 else "N O F I C E"
            elif row == middle + 1 and inner >= 37:
                text = "github.com/nofice-Fr/nofice-tools"
            else:
                text = ""
            lines.append("│" + text[:inner].center(inner) + "│")
        lines.append("└" + "─" * inner + "┘")

        left = max(0, (cols - w) // 2)
        logo_left = max(0, (cols - logo_width) // 2)
        top = max(0, (rows - (len(logo) + len(lines) + 1)) // 2)
        _clear()
        if top:
            print("\n" * top, end="")
        for line in logo:
            print(" " * logo_left + Colorate.Horizontal(Colors.yellow_to_red, line))
        for line in lines:
            print(" " * left + Colorate.Horizontal(Colors.yellow_to_red, line))
        time.sleep(delay)
    time.sleep(0.25)
    return False


def _intro():
    cols, rows = _terminal_size()
    if _money_rain(cols, rows):
        return
    _panel_open(cols, rows)


_intro()
os.system("cls")

ascii = Colorate.Horizontal(Colors.yellow_to_red,"""
┌──Discord 1/2─────────────┐┌─Osint / Csint────────────┐┌─Network / Web────────────┐
│                          ││                          ││                          │  █  █ ████ ████ ████  ███ ████
│ [1] ID to Bot            ││ [24] Dox Template        ││ [47] IP Generator        │  ██ █ █  █ █      █  █    █
│ [2] Nuke bot             ││ [25] Ez searcher         ││ [48] IP Lookup           │  █ ██ █  █ ███    █  █    ███
│ [3] Nitro Generator      ││ [26] Email Lookup        ││ [49] IP Pinger           │  █  █ █  █ █      █  █    █
│ [4] Server info          ││ [27] Email Tracker       ││ [50] Port Scanner        │  █  █ ████ █    ████  ███ ████
│ [5] Friends Block        ││ [28] Username Tracker    ││ [51] IP Scanner          │
│ [6] DM Deleter           ││ [29] Free intelX (No Pro)││ [52] Website Info Scan   │  Author : k2s
│ [7] Friends Deleter      ││ [30] Phone Lookup        ││ [53] Website Vuln Scan   │  github.com/nofice-Fr/nofice-tools
│ [8] Token Generator      ││ [31] Insta Profil Scrap  ││ [54] DoS (DDoS) Prox/sock│  Pages : 1/3
│ [9] Hypesquad changer    ││ [32] Osint Beginer       ││ [55] Proxy Extractor     │
│ [10] Token info          ││ [33] IMG EXIF data       ││ [56] IP Grabber (.py)    │  [N] Next
│ [11] Token Joiner        ││ [34] Siren Lookup        ││ [57] Phishing Maker      │  [B] Back
│ [12] Language changer    ││ [35] Leak Check          ││ [58] Website Link Scrap  │  [I] Info
│ [13] Token Leaver        ││ [36] Csint Check         ││ [59] UDP Flood           │  [E] Exit
│ [14] Token Login         ││ [37] Name To Gender      ││ [60] TCP Client          │
│ [15] Mass DM             ││ [38] Fortnite Lookup     ││ [61] TCP Server          │  [H] Live Support
│ [16] Token Nuker         ││ [39] Redline Check       ││ [62] HTTP Flood          │
│ [17] Token Raider        ││ [40] Xbox Lookup         ││ [63] DoS (DDoS) Layer7   │
│ [18] Token Spammer       ││ [41] Email Permutator    ││ [64] Proxy Scraper       │
│ [19] Statut Changer      ││ [42] Document Timeline   ││ [65] Subdomain Scanner   │
│ [20] ID to Token         ││ [43] Name Footprint      ││ [66] Subdirectory Scanner│
│ [21] Webhook Deleter     ││ [44] Public Google Drive ││ [67] Port Opener         │
│ [22] Webhook Spammer     ││ [45] Website Metadata    ││ [68] Fortnite IP Sniffer │
│ [23] Webhook Info        ││ [46] Instagram Phone Num ││ [69] IP To Domain        │
└──────────────────────────┘└──────────────────────────┘└──────────────────────────┘
""")

def menu():
    while True:
        os.system('cls')
        print(ascii)
        choice = input(Colorate.Horizontal(Colors.yellow_to_red, "Nofice@Admin/Root> "))

        if choice in ['E', 'e']:
            exit()

        elif choice in ['I', 'i']:
            os.system('cls')
            script_path = os.path.join('settings', 'About.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice in ['h', 'H']:
            os.system('cls')
            script_path = os.path.join('settings', 'Support', 'Support.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice in ['N', 'n']:
            os.system('cls')
            script_path = os.path.join('settings', 'Pages', '2.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice == '1':
            os.system('cls')
            script_path = os.path.join('settings', 'Discord', 'Id to bot.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='2':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Nuke bot.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='3':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Nitro Gen.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='4':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Server info.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='5':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Block.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='6':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Dm deleter.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='7':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Friends deleter.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='8':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Gen.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='9':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'HS Changer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='10':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token info.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='11':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token joiner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='12':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Langue Changer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='13':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Leaver.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='14':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Login.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='15':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Mass DM.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='16':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Nuker.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='17':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Raider.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='18':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Token Spammer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='19':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Statut changer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='20':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'ID to Token.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='21':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Webhook Deleter.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='22':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Webhook Spammer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='23':
            os.system('cls')
            script_path = os.path.join('settings','Discord', 'Webhook info.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='24':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Dox create.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='25':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Ez search.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='26':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Email Lookup.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='27':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Email Tracker.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='28':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Username Tracker.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='29':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Free intelX.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='30':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Phone Lookup.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='31':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Insta Profile viewer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='32':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Osint Beginer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='33':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Image Metadata.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='34':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Siren Lookup.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='35':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Leak Check.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='36':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Csint Check.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='37':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Name To Gender.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='38':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Fortnite Lookup.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])
        
        elif choice =='39':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Stealer logs Check.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='40':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Gamertag to XUID.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='41':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Email Permutator.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='42':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Document Timeline.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='43':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Name Footprint.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='44':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Public Google Drive.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='45':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Metadata Website.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='46':
            os.system('cls')
            script_path = os.path.join('settings','Osint Csint', 'Instagram Phone Num.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])
        #======================= 46 / Dox osint =========================





        #======================= 46 / Dox osint =========================

        elif choice =='47':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Gen.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='48':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Lookup.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='49':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Pinger.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='50':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Port Scanner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='51':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Scanner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='52':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Web Scanner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='53':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Web Vuln.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='54':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'DDoS ProxySock.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='55':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Proxy extractor.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='56':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP Grabber.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='57':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Phishing.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='58':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Link Scrap.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='59':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'UDP Flood.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='60':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'TCP Client.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='61':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'TCP Server.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='62':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'http Flood.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='63':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'DDoS Layer7.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='64':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'ProxyScrap.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='65':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Subdomaine Scanner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='66':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Subdirectory Scanner.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='67':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Port Opener.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='68':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'Fortnite IP Sniffer.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])

        elif choice =='69':
            os.system('cls')
            script_path = os.path.join('settings','Network', 'IP To Domain.py')
            if os.path.isfile(script_path):
                subprocess.run(['python', script_path])


if __name__ == "__main__":
    menu()

    
