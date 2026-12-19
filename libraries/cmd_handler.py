import subprocess


def run_shell(cmd: str):
    command = cmd.split(" ")
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result