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
import requests
import random

os.system("cls")
print(Colorate.Horizontal(Colors.yellow_to_red,"""
┌─Github───────────────────┐┌─Others───────────────────┐┌─Discord 2/2──────────────┐
│                          ││                          ││                          │  █  █ ████ ████ ████  ███ ████
│ [70]                     ││ [93] Mullvad Gen         ││ [116] Webhook Nuker      │  ██ █ █  █ █      █  █    █
│ [71]                     ││ [94] Guns.lol Checker    ││ [117] Groupe Spammer     │  █ ██ █  █ ███    █  █    ███
│ [72]                     ││ [95] Credit Card Checker ││ [118] Mass Report        │  █  █ █  █ █      █  █    █
│ [73]                     ││ [96] Keylogger Maker     ││ [119] Server cloner      │  █  █ ████ █    ████  ███ ████
│ [74]                     ││ [97] Netflix Checker     ││ [120] Token Multi-Tools  │
│ [75]                     ││ [98] Tiktok Mass Report  ││                          │  Author : k2s
│ [76]                     ││ [99] Vbucks card Generate││                          │  github.com/nofice-Fr/nofice-tools
│ [77]                     ││ [100] Exe to Py          ││                          │  Pages : 2/3
│ [78]                     ││ [101] Azar Stealer       ││                          │
│ [79]                     ││ [102] Temp Mail          ││                          │  [N] Next
│ [80]                     ││ [103] CFX Lookup         ││                          │  [B] Back
│ [81]                     ││ [104] Spotify Downloader ││                          │  [I] Info
│ [82]                     ││ [105] Crypt URL Bypasser ││                          │  [E] Exit
│ [83]                     ││ [106] CFX Scrapper       ││                          │
│ [84]                     ││ [107]                    ││                          │  [H] Live Support
│ [85]                     ││ [108]                    ││                          │
│ [86]                     ││ [109]                    ││                          │
│ [87]                     ││ [110]                    ││                          │
│ [88]                     ││ [111]                    ││                          │
│ [89]                     ││ [112]                    ││                          │
│ [90]                     ││ [113]                    ││                          │
│ [91]                     ││ [114]                    ││                          │
│ [92]                     ││ [115]                    ││                          │
└──────────────────────────┘└──────────────────────────┘└──────────────────────────┘
"""))
choice = input(Colorate.Horizontal(Colors.yellow_to_red, "Nofice@Admin/Root> "))

while True:
#==================System==================
    if choice =='E':
        exit()
    if choice =='e':
        exit()

    elif choice in ['N', 'n']:
        os.system('cls')
        script_path = os.path.join('settings', 'Pages', 'OT.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    elif choice in ['h', 'H']:
        os.system('cls')
        script_path = os.path.join('settings', 'Support', 'Support.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='i':
        os.system('cls')
        script_path = os.path.join('settings', 'About.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='I':
        os.system('cls')
        script_path = os.path.join('settings', 'About.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='b':
        os.system('cls')
        script_path = os.path.join('main.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='B':
        os.system('cls')
        script_path = os.path.join('main.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    #==================System==================


    if choice =='93':
        os.system('cls')
        script_path = os.path.join('settings', 'Generator', 'Mullvad.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])
        
    if choice =='94':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'guns.lol.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='95':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'CC Checker.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])


    if choice =='96':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'KeyLogger Maker.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='97':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Netflix Checker.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='98':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Tiktok Mass Report.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='99':
        os.system('cls')
        script_path = os.path.join('settings', 'Generator', 'Vbucks.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='100':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Exe to Py.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='101':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'AzarNuker.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='102':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'TempMail.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='103':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'CFX Lookup.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='104':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Spotify downloader.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='105':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Bypass URL.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='106':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'CFX Scrapper.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    #=================Other=================



    #=================Other=================

    if choice =='116':
        os.system('cls')
        script_path = os.path.join('settings', 'others', 'Grab deleter.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='117':
        os.system('cls')
        script_path = os.path.join('settings', 'Discord', 'Groupe Spam.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='118':
        os.system('cls')
        script_path = os.path.join('settings', 'Discord', 'Mass Report.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='119':
        os.system('cls')
        script_path = os.path.join('settings', 'Discord', 'Server cloner.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='120':
        os.system('cls')
        script_path = os.path.join('settings', 'Raider', 'Raider.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])





