import requests
import webbrowser
import os
import sys

version_url = "https://gist.github.com/CEVO4/ac7dcd56f86f47617f0e566826efe6c5/raw/f636e8e98364c9021a65e9d41d09bb1409f5f7d8/version.txt"
file_url = "https://raw.githubusercontent.com/CEVO4/579/refs/heads/main/4.exe"
local_version = "1.0"  # mevcut sürüm

video_url = "https://music.youtube.com/watch?v=28t6FdL3OVw"  # istediğin video

def check_update():
    try:
        r = requests.get(version_url, timeout=3)
        online_version = r.text.strip()
        if online_version != local_version:
            update_program()
    except:
        pass

def update_program():
    exe_path = sys.argv[0]
    update_path = exe_path + ".new"

    r = requests.get(file_url)
    with open(update_path, "wb") as f:
        f.write(r.content)

    os.replace(update_path, exe_path)

def main():
    check_update()
    webbrowser.open(video_url)

if __name__ == "__main__":
    main()
