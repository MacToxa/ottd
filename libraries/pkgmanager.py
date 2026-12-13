import platform

import cmd_handler as cmd


def identify_os():
    global system
    if "Darwin" in platform.version(): system = "macOS"
    if "Ubuntu" in platform.version(): system = "Ubuntu"
    if "Arch" in platform.version(): system = "Arch"
    return system

def pkg_download(package: str, print=False) -> bool: # finish this up
    identify_os()
    if system == "macOS":
        if cmd.run_shell("brew") == FileNotFoundError:
            print("No package manager found!")
            return False
    if system == "Arch":
        if cmd.run_shell("pacman") == FileNotFoundError:
            print("No package manager found!")
            return False
        elif cmd.run_shell(f"sudo pacman -S --noconfirm {package}"):
            pass # finish this up
            

pkg_download("a")