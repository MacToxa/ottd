import argparse
import os
import pathlib
import shutil
import toml
import platform
# unarchivers
import tarfile
import zipfile
# path variables
from paths import * # IMPORTANT! implement nt paths too for windows compat
# libraries
import libraries.networking as net
import libraries.cmd_handler as cmd

parser = argparse.ArgumentParser()
parser.add_argument("-D", "--download", help="Download OpenTTD versions; use the repository-version format")
parser.add_argument("-L", "--launch", help="Launch OpenTTD versions; use the repository-version format")
parser.add_argument("-U", "--uninstall", help="Remove installed OpenTTD versions; use the repository-version format")
parser.add_argument("-V", "--versions", action="store_true", help="List installed OpenTTD versions")
parser.add_argument("-Vv", "--version", action="store_true", help="Show the version and feature information")
parser.add_argument("-S", "--search", help="Fetch information on OpenTTD versions; use the repository-version format")
parser.add_argument("-R", "--repositories", action="store_true", help="List the available repositories and the versions they contain for sure")
parser.add_argument("--setup", action="store_true", help="Set up everything (Arch Linux only)")
parser.add_argument("--update", action="store_true", help="Update everything")
args = parser.parse_args()


# friendly reminder to myself to replace every variable fully
curr_repo = None
download_ver = None
with open("repositories.toml", "r") as repos_file:
    repos = toml.load(repos_file)
    if args.download != None:
        try:
            curr_repo = str(args.download).split("-", 1)[0]
            download_ver = str(args.download).split("-", 1)[1]
            repo_name = repos[curr_repo]["name"]
            repo_url = repos[curr_repo][f"url_{platform.system().lower()}"].format(ver = download_ver)
            repo_filename = repos[curr_repo][f"filename_{platform.system().lower()}"].format(ver = download_ver)
            repo_verified = repos[curr_repo]["verified"]
        except IndexError:
            exit("Download argument only supports this format: repo-version")

def version_scan(printing=False):
    versions = []
    try:
        for version in pathlib.Path(instance_dir).iterdir():
            versions.append(str(version).split("/instances/")[1])
    except FileNotFoundError:
        pass
    if printing:
        print("Installed OpenTTD versions:")
        if versions != []:
            for repo in repos:
                print(f" - {repos[repo]["name"]}:")
                for version in versions:
                    if version.split("-", 1)[0] == repos[repo]["name"]:
                        print(f"   * {version.split("-", 1)[1]}")
        else:
            print(" - No OpenTTD versions installed.")
    else: 
        return versions

def repository_scan(printing=False):
    if printing:
        print("Configured repositories:")
        for repo in repos:
            try: print(f" - {repos[repo]["name"]} ({repos[repo][f"url_{platform.system().lower()}"]})")
            except KeyError: print(f" - {repos[repo]["name"]} (repository not available for this system)")
            for ver in repos[repo]["verified"]:
                print(f"  * {ver}")
    else: 
        return repos

def download_openttd():
    net.download(repo_url)
    if ".xz" in repo_filename:
        with tarfile.open(repo_filename, "r:xz") as downloaded_tar:
            downloaded_tar.extractall(path=instance_dir)
            print("untar successful")
            os.remove(repo_filename)
            print("deleting tar sucessful")
            os.rename(f"{instance_dir}{repo_filename.strip(".tar.xz")}", f"{instance_dir}{repo_name}-{download_ver}")
            print("folder rename successful")
    elif ".zip" in repo_filename:
        with zipfile.ZipFile(repo_filename) as downloaded_zip:
            downloaded_zip.extractall(path=f"{instance_dir}{repo_name}-{download_ver}/")
            print("unzip successful")
            os.remove(repo_filename)
            print("deleting zip sucessful")
    elif ".dmg" in repo_filename:
        exit(f".dmg installations are not supported, install the OpenTTD.app manually into {instance_dir}{repo_name}-{download_ver} or use a repository with .zip files instead")
    print("installation successful")

if args.download != None and f"{repo_name}-{download_ver}" not in version_scan():
    if download_ver in repo_verified:
        download_openttd()
    else:
        print("The file has not been verified to exist")
        response = input("Try to download? (y/n) ")
        if response == "y" or response == "Y":
            download_openttd()
elif args.download != None and f"{repo_name}-{download_ver}" in version_scan():
    print("Version already downloaded")

if args.launch != None: # replace os.system with cmd.run_shell
    if platform.system().lower() == "linux":
        os.system(f"{instance_dir}{args.launch}/openttd") # add support for adding arguments to openttd launches
    elif platform.system().lower() == "darwin":
        print(cmd.run_shell(f"{instance_dir}{args.launch}/OpenTTD.app")) # currently does not work because of mac permission shenanigans

if args.versions:
    version_scan(True)

if args.repositories:
    repository_scan(True)

if args.setup:
    userinput = input("The setup script requires elevation. Do you want to run it? Y/N ")
    if userinput == "y" or userinput == "Y":
        cmd.run_shell(f"python3 {alt_root_dir}updater.py --setup")

if args.update:
    userinput = input("Update the app, repositories, libraries, and soundfont? Y/N ")
    if userinput == "y" or userinput == "Y":
            cmd.run_shell(f"python3 {alt_root_dir}updater.py --update")

if args.uninstall != None:
    try: 
        shutil.rmtree(f"{instance_dir}{args.uninstall}")
    except FileNotFoundError: 
        print("Version not found")
    else:
        print("Version uninstalled successfully")

if args.version:
    print("                                       OTTD 1.0")
    print()
    print("                                       Features:")
    print("""                   (planned features are denoted by an asterisk)

    - Downloading and installing OpenTTD official and community-made versions
    - Launching OpenTTD versions
    - Uninstalling OpenTTD versions
    * Instancing OpenTTD options and BaNaNaS content
    * Providing a configuration file for custom repositories
    * Browsing BaNaNaS and managing its content through the terminal
    * Fetching information on OpenTTD versions (their changelog for example)
    """) # make this fetch the info from the readme