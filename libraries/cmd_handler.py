import subprocess


def run_shell(cmd: str):
    command = cmd.split(" ")
    for i in command:
        if "" in command:
            command.remove("")
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result