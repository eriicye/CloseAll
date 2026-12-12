import psutil
import time

SLEEP = 5

ALL_APPS = ["msedge", "copilot", "code.exe",
              "spotify.exe", "taskmgr", "systemsettings",
              "phoneexperiencehost", "whatsapp", "discord",
            "roblox", "intellij", "clion", "minecraft", "pycharm"]

CERTAIN_APPS = ["phoneexperiencehost", "whatsapp", "discord", "roblox", "minecraft"]

def close_apps(apps: list[str]):
    for app in apps:
        for proc in psutil.process_iter(["pid", "name"]):
            try:
                if app.lower() in proc.name().lower():
                    proc.terminate()

            except psutil.NoSuchProcess:
                pass

user_input = input("Close all apps (1) or block certain ones? (2): ")

if user_input == "1":
    close_apps(ALL_APPS)

else:
    while True:
        close_apps(CERTAIN_APPS)
        time.sleep(5)
