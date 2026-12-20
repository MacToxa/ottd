import argparse
import os
import sys

import libraries.cmd_handler as cmd
import libraries.networking as net
import libraries.pkgmanager as pkg

# path variables
from paths import soundfont_dir, soundfont_license_path, soundfont_path, userpath

# updater variables
soundfont_link = "https://github.com/mactoxa/ottd/raw/refs/heads/main/soundfont/GeneralUser-GS.sf2"
soundfont_license_link = "https://github.com/mactoxa/ottd/raw/refs/heads/main/soundfont/LICENSE.txt"

parser = argparse.ArgumentParser()
parser.add_argument("--setup", help="Set up everything (accepts either build, download, or only-openttd)")
parser.add_argument("--update", action="store_true", help="Update everything")
args = parser.parse_args()

if args.setup:
    if args.setup == "build":
        python_cmd = None
        pip_cmd = None
        try:
            if cmd.run_shell("python"):
                python_cmd = "python"
            if cmd.run_shell("python3"):
                python_cmd = "python3"
            if cmd.run_shell("pip"):
                pip_cmd = "pip"
            if cmd.run_shell("pip3"):
                pip_cmd = "pip3"
        except FileNotFoundError: pass
        if python_cmd == None: sys.exit("Python is not installed, install it before attempting to build")
        
        print(f"Default installation directory is {userpath}/ottd/app/")
        prompt = input("Install? Y/N")
        if prompt != "y" or prompt != "Y":
            sys.exit()
        
        print("OTTD: Downloading app")
        excluded = {
            "soundfont",
        }
        net.github_download(excluded, "MacToxa/ottd", "main", f"{userpath}/ottd/app")
        
        if os.path.isfile(f"{userpath}/.bashrc"): rc_file = ".bashrc"
        elif os.path.isfile(f"{userpath}/.zshrc"): rc_file = ".zshrc"
        
    if pkg.identify_os() == "arch":
        if pkg.download("timidity++") == True:
            print("OTTD: Installed timidity")
        else:
            sys.exit("OTTD: Failed to install timidity")
    if not os.path.exists(soundfont_path):
        if net.download(soundfont_link, soundfont_dir):
            print("OTTD: Soundfont download successful")
        else:
            sys.exit("OTTD: Soundfont download failed")
    else:
        print("OTTD: Soundfont already exists")
    
    if not os.path.exists(soundfont_license_path):
        if net.download(soundfont_license_link, soundfont_license_path):
            print("OTTD: Soundfont license download successful")
        else:
            sys.exit("OTTD: Soundfont license download failed")
    else:
        print("OTTD: Soundfont license already exists")