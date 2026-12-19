import os
import sys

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