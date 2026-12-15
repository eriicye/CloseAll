import psutil
import time

SLEEP = 5

ALL_APPS = ["msedge", "copilot", "code.exe",
              "spotify.exe", "taskmgr", "systemsettings",
              "phoneexperiencehost", "whatsapp", "discord",
            "roblox", "intellij", "clion", "minecraft", "pycharm"]

CERTAIN_APPS = ["phoneexperiencehost", "whatsapp", "discord", "roblox", "minecraft"]

HOST_FILE = "C:/Windows/System32/drivers/etc/hosts"
REDIRECT_IP = "127.0.0.1"

BLOCKED_SITES = ["www.instagram.com", "www.tiktok.com", "www.chess.com",
                 "www.youtube.com/shorts", "www.reddit.com", "www.x.com",
                 "www.amazon.com.au", "www.roblox.com", "web.whatsapp.com",
                 "www.snapchat.com", "www.ebay.com.au", ""]

def close_apps(apps: list[str]):
    for app in apps:
        for proc in psutil.process_iter(["pid", "name"]):
            try:
                if app.lower() in proc.name().lower():
                    proc.terminate()

            except psutil.NoSuchProcess:
                pass

def block_websites() -> None:
    with open(HOST_FILE, "w") as file:
        print(file)

def unblock_websites() -> None:
    pass

block_websites()

# user_input = input("Close all apps (1) or block certain ones? (2): ")
#
# # if user_input == "1":
# #     close_apps(ALL_APPS)
# #
# # else:
# #     while True:
# #         close_apps(CERTAIN_APPS)
# #         time.sleep(5)
