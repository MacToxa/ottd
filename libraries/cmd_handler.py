import subprocess

def run_shell(cmd: str):
    command = cmd.split(" ")
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        result = result.stdout
    except FileNotFoundError:
        result = FileNotFoundError
    else:
        return result