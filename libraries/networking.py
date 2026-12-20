import os
import sys
from pathlib import Path

import requests

from . import cmd_handler as cmd


def download(url: str, path=None):
    try: 
        cmd.run_shell("wget")
        wget_download(url, path)
    except FileNotFoundError:
        print("Falling back to curl: wget not in PATH")
        curl_download(url, path)

def wget_download(url: str, path=None):
    if path != None:
        wget = cmd.run_shell(f"wget -P {path} {url}")
    else:
        wget = cmd.run_shell(f"wget {url}")
        if "saved" in wget:
            print("download successful")
        else:
            sys.exit("download failed")

def curl_download(url: str, path=None):
    if path != None:
        curl = cmd.run_shell(f"curl -L -o {path} {url}")
    else:
        curl = cmd.run_shell(f"curl -L -O {url}")  # noqa: F841
        filename = url.split("/")[-1]
        try:
            if os.path.getsize(filename) > 0:
                print("download successful")
            else:
                sys.exit("download failed")
        except FileNotFoundError:
            sys.exit("download failed")
def github_download(excluded_paths: set, repo:str, branch:str, destination:str):
    API = f"https://api.github.com/repos/{repo}/git/trees/{branch}"

    request = requests.get(API, params={"recursive": "1"})
    request.raise_for_status()

    tree = request.json()["tree"]

    def excluded(path):
        parts = Path(path).parts

        for pattern in excluded_paths:
            if "/" in pattern:
                if path == pattern or path.startswith(pattern + "/"):
                    return True
            elif pattern in parts:
                return True
        return False

    for item in tree:
        if item["type"] != "blob":
            continue

        output_path = item["path"]

        if excluded(output_path):
            continue

        output = destination / output_path
        output.parent.mkdir(parents=True, exist_ok=True)

        result = requests.get(f"https://raw.githubusercontent.com/{repo}/{branch}/{output_path}")
        result.raise_for_status()

        output.write_bytes(result.content)
        print(f"OTTD: Downloaded: {output_path}")

    print("OTTD: App download complete")
