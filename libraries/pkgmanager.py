import platform
import cmd_handler as cmd

def identify_os():
    global system
    if "Darwin" in platform.version(): system = "macOS"
    if "Ubuntu" in platform.version(): system = "Ubuntu"
    return system

def pkg_download(package: str) -> bool: # finish this up
    identify_os()
    if system == "macOS":
        if cmd.run_shell("brew") == FileNotFoundError:
            print("No package manager found!")
            return False

pkg_download("a")