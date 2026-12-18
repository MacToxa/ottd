import platform

import cmd_handler as cmd

managers = {
    "pacman": {
        "sudo": True,
        "install": "-S --no-confirm"
    }, 
    "brew": {
        "sudo": False,
        "install": "install"
    }}

def identify_os():
    global system
    if "Darwin" in platform.version(): system = "macos"
    if "Ubuntu" in platform.version(): system = "ubuntu"
    if "Arch" in platform.version(): system = "arch"
    return system

def download(package: str, print=False) -> bool: # finish this up
    for i in managers:
        try: 
            if cmd.run_shell(i):
                manager = i
                break
        except FileNotFoundError: pass
    if manager:
        cmd.run_shell(f"{manager} {managers[manager]["install"]} {package}")
    else: return FileNotFoundError
    
download("a")