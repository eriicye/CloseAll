import sys
import psutil
import time
import ctypes

SLEEP = 5

ALL_APPS = ["msedge", "copilot", "code.exe",
              "spotify.exe", "taskmgr", "systemsettings",
              "phoneexperiencehost", "whatsapp", "discord",
            "roblox", "intellij", "clion", "minecraft"]

CERTAIN_APPS = ["phoneexperiencehost", "whatsapp", "discord", "roblox", "minecraft"]

HOST_FILE = "C:/Windows/System32/drivers/etc/hosts"
TEST = r"C:/Users/eriii/Downloads/Untitled.txt"
REDIRECT_IP = "127.0.0.1"

BLOCKED_SITES = ["www.instagram.com", "www.tiktok.com", "www.chess.com",
                 "www.youtube.com/shorts", "www.reddit.com", "x.com",
                 "www.amazon.com.au", "www.roblox.com", "web.whatsapp.com",
                 "www.snapchat.com", "www.ebay.com.au", "www.facebook.com"]

CONTENT = '''# Copyright (c) 1993-2009 Microsoft Corp.
#
# This is a sample HOSTS file used by Microsoft TCP/IP for Windows.
#
# This file contains the mappings of IP addresses to host names. Each
# entry should be kept on an individual line. The IP address should
# be placed in the first column followed by the corresponding host name.
# The IP address and the host name should be separated by at least one
# space.
#
# Additionally, comments (such as these) may be inserted on individual
# lines or following the machine name denoted by a '#' symbol.
#
# For example:
#
#      102.54.94.97     rhino.acme.com          # source server
#       38.25.63.10     x.acme.com              # x client host
#
# localhost name resolution is handled within DNS itself.
#	127.0.0.1       localhost
#	::1             localhost
'''

def close_apps(apps: list[str]):
    for app in apps:
        for proc in psutil.process_iter(["pid", "name"]):
            try:
                if app.lower() in proc.name().lower():
                    proc.terminate()

            except psutil.NoSuchProcess:
                pass

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    # Relaunch the script with admin rights
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1
    )
    sys.exit()

def block_websites() -> None:
    with open(HOST_FILE, "a") as file:
        for website in BLOCKED_SITES:
            file.write(f"\n{REDIRECT_IP} {website}")

def unblock_websites() -> None:
    with open(HOST_FILE, "w") as file:
        file.write(CONTENT)

global user_input
def showOptions() -> None:
    print('''
    1 - Close all apps
    2 - Block certain apps
    3 - Block websites
    4 - Block websites and apps
    5 - Unblock websites
    6 - Quit
    ''')
    global user_input
    user_input = input("What would you like to do?: ")

showOptions()
try:
    while user_input != "6":
        if user_input == "1":
            print("Closing all apps")
            close_apps(ALL_APPS)

        elif user_input == "2":
            print("Blocking certain apps indefinitely (Ctrl+C to quit)")

            while True:
                close_apps(CERTAIN_APPS)
                time.sleep(SLEEP)

        elif user_input == "3":
            print("Blocked websites")

            block_websites()

        elif user_input == "4":
            print("Blocked websites and apps indefinitely")

            block_websites()

            while True:
                close_apps(CERTAIN_APPS)
                time.sleep(SLEEP)

        elif user_input == "5":
            print("Websites unblocked")
            unblock_websites()

        showOptions()

finally:
    unblock_websites()
    print("Websites unblocked")
