import argparse
import os

import libraries.networking as net
import libraries.pkgmanager as pkg

# path variables
from paths import soundfont_dir, soundfont_license_path, soundfont_path

# updater variables
soundfont_link = "https://github.com/mactoxa/ottd/raw/refs/heads/main/soundfont/GeneralUser-GS.sf2"
soundfont_license_link = "https://github.com/mactoxa/ottd/raw/refs/heads/main/soundfont/LICENSE.txt"

parser = argparse.ArgumentParser()
parser.add_argument("--setup", action="store_true", help="Set up everything")
parser.add_argument("--update", action="store_true", help="Update everything")
args = parser.parse_args()

if args.setup:
    if pkg.identify_os() == "arch":
        if pkg.download("timidity++") == True:
            print("OTTD: Installed timidity")
        else:
            exit("OTTD: Failed to install timidity")
    
    if not os.path.exists(soundfont_path):
        if net.download(soundfont_link, soundfont_dir):
            print("OTTD: Soundfont download successful")
        else:
            exit("OTTD: Soundfont download failed")
    else:
        print("OTTD: Soundfont already exists")
    
    if not os.path.exists(soundfont_license_path):
        if net.download(soundfont_license_link, soundfont_license_path):
            print("OTTD: Soundfont license download successful")
        else:
            exit("OTTD: Soundfont license download failed")
    else:
        print("OTTD: Soundfont license already exists")