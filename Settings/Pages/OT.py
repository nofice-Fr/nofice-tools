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

print(Colorate.Horizontal(Colors.yellow_to_red,"""
┌─github.com/dawa4real─────┐┌──────────────────────────┐┌──────────────────────────┐
│                          ││                          ││                          │  █  █ ████ ████ ████  ███ ████
│ [1] Dox Create           ││                          ││                          │  ██ █ █  █ █      █  █    █
│ [2] EMAIL BOMBER         ││                          ││                          │  █ ██ █  █ ███    █  █    ███
│ [3] email info           ││                          ││                          │  █  █ █  █ █      █  █    █
│ [4] email spam reset     ││                          ││                          │  █  █ ████ █    ████  ███ ████
│ [5] Dawa Gen             ││                          ││                          │
│ [6] Ip Lookup            ││                          ││                          │  Author : k2s
│ [7] IP Gen               ││                          ││                          │  github.com/nofice-Fr/nofice-tools
│ [8] IP Localisation      ││                          ││                          │  Pages : 3/3
│ [9] IP Lookup            ││                          ││                          │
│ [10] Open Port           ││                          ││                          │  [N] Next
│ [11] IP Operator         ││                          ││                          │  [B] Back
│ [12] IP Pinger           ││                          ││                          │  [I] Info
│ [13] Name Finder         ││                          ││                          │  [E] Exit
│ [14] Nitro Gen           ││                          ││                          │
│ [15] Search Data Base    ││                          ││                          │  [H] Live Support
│ [16] Simple Dox          ││                          ││                          │
│ [17] INSTALL DAWA TOOLS  ││                          ││                          │
│                          ││                          ││                          │
│                          ││                          ││                          │
│                          ││                          ││                          │
│                          ││                          ││                          │
│                          ││                          ││                          │
│                          ││                          ││                          │
└──────────────────────────┘└──────────────────────────┘└──────────────────────────┘
"""))
choice = input(Colorate.Horizontal(Colors.yellow_to_red, "Nofice@Admin/Root> "))

while True:
#==================System==================
    if choice =='E':
        exit()
    if choice =='e':
        exit()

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
        script_path = os.path.join('settings','Pages','2.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='B':
        os.system('cls')
        script_path = os.path.join('settings','Pages','2.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    #==================System==================

    if choice =='1':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_dox_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='2':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Email_bomber_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='3':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Email_info_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='4':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Email_spam_reset_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='5':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_gen_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='6':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_all_lookup_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='7':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_gen_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='8':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_localisation_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='9':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Ip_lookup_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='10':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_openport_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='11':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_operator_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='12':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_IP_pinger_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='13':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Name_finder_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='14':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Nitro_gen_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='15':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_Searsh_data_base_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='16':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'dawa_simple_dox_fr.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

    if choice =='17':
        os.system('cls')
        script_path = os.path.join('settings', 'OthersTools', 'dawa4real', 'install.py')
        if os.path.isfile(script_path):
            subprocess.run(['python', script_path])

