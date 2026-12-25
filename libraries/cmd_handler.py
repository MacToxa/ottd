import shlex
import subprocess


def run_shell(cmd: str):
    command = shlex.split(cmd)
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result