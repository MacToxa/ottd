import argparse
import os
import pathlib
import platform
import shutil
import sys

# unarchivers
import tarfile
import zipfile

import requests
import toml
from github import Github

# libraries
import libraries.cmd_handler as cmd
import libraries.networking as net

# path variables
from paths import *  # IMPORTANT! implement nt paths too for windows compat

parser = argparse.ArgumentParser()
parser.add_argument("-D", "--download", help="Download OpenTTD versions; use the repository-version format")
parser.add_argument("-L", "--launch", help="Launch OpenTTD versions; use the repository-version format")
parser.add_argument("-U", "--uninstall", help="Remove installed OpenTTD versions; use the repository-version format")
parser.add_argument("-V", "--versions", action="store_true", help="List installed OpenTTD versions")
parser.add_argument("-Vv", "--version", action="store_true", help="Show the version and feature information")
parser.add_argument("-R", "--repositories", action="store_true", help="List the available repositories and their information")
parser.add_argument("-Rv", "--repositories-verbose", action="store_true", help="List the available repositories and the versions they contain for sure")
parser.add_argument("-F", "--fetch", help="Fetch information on OpenTTD versions; use the repository-version format")
parser.add_argument("-S", "--sync", nargs="?", const=True, help="Fetch the available versions for available repositories, or a specific one")
parser.add_argument("--setup", action="store_true", help="Set up everything")
parser.add_argument("--update", action="store_true", help="Update everything")
args = parser.parse_args()

supported_extensions = {
    ".zip",
    ".tar.xz"
}

with open("config.toml", "r") as config_file:
    config = toml.load(config_file)
try:
    with open("repository_cache.toml", "r") as cache_file:
        repository_cache = toml.load(cache_file)
except FileNotFoundError: print("No repository cache file found: run --sync")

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
            repo_type = repos[curr_repo]["type"]
            repo_model = repos[curr_repo]["model"]
            if repo_type != "nosync":
                try: repo_verified = repository_cache[curr_repo]["verified"]
                except KeyError: print(f"Available versions aren't cached for this repo: run --sync {repo_name}")
            try:
                repo_fancyname = repos[curr_repo]["fancy_name"]
            except KeyError:
                repo_fancyname = repos[curr_repo]["name"]
        except IndexError:
            sys.exit("Download argument only supports this format: repo-version")
    if args.launch != None:
        curr_repo = str(args.launch).split("-", 1)[0]
        launch_ver = str(args.launch).split("-", 1)[1]
        repo_name = repos[curr_repo]["name"]
        try:
            repo_fancyname = repos[curr_repo]["fancy_name"]
        except KeyError:
            repo_fancyname = repos[curr_repo]["name"]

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

def repository_scan(printing=False, verbose=False):
    if printing:
        print("Configured repositories:")
        for repo in repos:
            if verbose:
                try: print(f" - {repos[repo]["name"]} ({repos[repo][f"url_{platform.system().lower()}"]})")
                except KeyError: print(f" - {repos[repo]["name"]} (repository not available for this system)")
                try:
                    for ver in repository_cache[repo]["verified"]:
                        print(f"  * {ver}")
                except KeyError: print(f"  * {repos[repo]["name"]} does not support automatic syncing; you might have to add verified versions manually")
            else:
                print(f" - {repos[repo]["name"]}")
                try: 
                    if repos[repo]["type"] != "nosync":
                        print("   ✅ Supports syncing")
                    elif repos[repo]["model"] == "rolling":
                        if repos[repo]["type"] != "nosync":
                            print("   🟨 Requires syncing")
                        else:
                            print("   ⭕️ Should require syncing, but doesn't (may be unreliable)")
                    else: 
                        print("   ❌ Doesn't support syncing")
                    try: 
                        if repos[repo][f"url_{platform.system().lower()}"]:
                            print("   ✅ Available for this OS")
                    except KeyError: 
                        print("   ❌ Unavailable for this OS")
                    if repos[repo]["model"] != "rolling":
                        print("   ✅ All versions are available")
                    else:
                        print("   ❌ Only the latest version is available")
                    installation = False
                    for extension in supported_extensions:
                        if extension in repos[repo][f"filename_{platform.system().lower()}"]:
                            installation = True
                            break 
                    if installation:
                        print("   ✅ Automatic installation supported")
                    else:
                        print("   ❌ Manual installation required")
                except KeyError: continue
    else: 
        return repos

def repository_sync(repo: str):
    # get the index.html
    print(f"Requesting {repos[repo]["name"]}")
    try: repo_index = str(requests.get(repos[repo]["base_url"]).content)
    except KeyError: print(f"{repos[repo]["name"]} does not support syncing; skipping over this repo"); return
    print(f"Indexing {repos[repo]["name"]}")
    repo_index = repo_index.split('"')
    # strip html elements from the index.html
    for i, x in enumerate(repo_index):
        if "href=" in x:
            del repo_index[i]
    repo_index = repo_index[repo_index.index("../"):]
    del repo_index[0]
    repo_index = repo_index[:repo_index.index(next(x for x in repo_index if "</a>" in x))]
    print(f"Registering the available versions for {repos[repo]["name"]}")
    # strip hyperlinks that are not folders
    repo_vers = repo_index
    repo_vers = [x.strip("/") for x in repo_vers if "/" in x]
    # writing the results
    print("Caching the results")
    repository_cache.setdefault(repo, {})["verified"] = repo_vers
    repository_cache.setdefault(repo, {})["index"] = repo_index
    with open("repository_cache.toml", "w") as cache_file:
        toml.dump(repository_cache, cache_file)
    print(f"Synced {repos[repo]["name"]}")

def download_openttd(): # add hash checking, rework the entire script
    net.download(repo_url)
    macos_app = False
    if ".xz" in repo_filename:
        with tarfile.open(repo_filename, "r:xz") as downloaded_tar:
            layered_tar = False
            for file in downloaded_tar.getmembers():
                if file.is_dir() and ".app" not in str(file):
                    layered_tar = True
                if ".app" in str(file):
                    macos_app = True
            if layered_tar:
                downloaded_tar.extractall(path=instance_dir)
                print("untar successful")
                os.remove(repo_filename)
                print("deleting tar sucessful")
                os.rename(f"{instance_dir}{repo_filename.strip(".tar.xz")}", f"{instance_dir}{repo_name}-{download_ver}")  # noqa: B005
                print("folder rename successful")
            else:
                downloaded_tar.extractall(path=f"{instance_dir}{repo_name}-{download_ver}/")
                print("untar successful")
                os.remove(repo_filename)
                print("deleting tar sucessful")
    elif ".zip" in repo_filename:
        with zipfile.ZipFile(repo_filename) as downloaded_zip:
            layered_zip = False
            for file in downloaded_zip.infolist():
                if file.is_dir() and ".app" not in str(file):
                    layered_zip = True
                if ".app" in str(file):
                    macos_app = True
            if layered_zip:
                downloaded_zip.extractall(path=instance_dir)
                print("unzip successful")
                os.remove(repo_filename)
                print("deleting zip sucessful")
                os.rename(f"{instance_dir}{repo_filename.strip(".zip")}", f"{instance_dir}{repo_name}-{download_ver}")
                print("folder rename successful")
            else:
                downloaded_zip.extractall(path=f"{instance_dir}{repo_name}-{download_ver}/")
                print("unzip successful")
                os.remove(repo_filename)
                print("deleting zip sucessful")
    elif ".dmg" in repo_filename:
        sys.exit(f".dmg installations are not supported, install the OpenTTD.app manually into {instance_dir}{repo_name}-{download_ver} or use a repository with .zip files instead")
    
    if macos_app:
        cmd.run_shell(f"xattr -dr com.apple.quarantine {instance_dir}{repo_name}-{download_ver}/OpenTTD.app")
        cmd.run_shell(f"chmod +x {instance_dir}{repo_name}-{download_ver}/OpenTTD.app/Contents/MacOS/openttd")
        print("fixed macOS permission issues")
        app_path = pathlib.Path(instance_dir) / f"{repo_name}-{download_ver}" / "OpenTTD.app"
        new_path = app_path.parent / f"{repo_fancyname} {download_ver}.app"
        app_path.rename(new_path)
        print("renamed the .app file")
    
    print("installation successful")

if args.download != None and f"{repo_name}-{download_ver}" not in version_scan():
    if repo_type != "nosync":
        if config["network"]["auto_sync"]:
            repository_sync(repo_name)
        if download_ver in repo_verified:
            download_openttd()
        else:
            print("The file has not been verified to exist, sync your repo or fetch the version data to verify")
            response = input("Try to download? (y/n) ")
            if response == "y" or response == "Y":
                download_openttd()
    else: download_openttd()
elif args.download != None and f"{repo_name}-{download_ver}" in version_scan():
    print("Version already downloaded")

if args.launch != None:
    try: 
        if platform.system().lower() == "linux":
            print(cmd.run_shell(f"{instance_dir}{args.launch}/openttd {config["launch"]["default_args"]}"))
        elif platform.system().lower() == "darwin":
            try: 
                print(cmd.run_shell(f"{instance_dir}{args.launch}/OpenTTD.app/Contents/MacOS/openttd {config["launch"]["default_args"]}"))
            except FileNotFoundError:
                print(cmd.run_shell(f'"{instance_dir}{args.launch}/{repo_fancyname} {launch_ver}.app/Contents/MacOS/openttd" {config["launch"]["default_args"]}'))
    except FileNotFoundError:
        sys.exit("Version not found")

if args.versions:
    version_scan(printing=True)

if args.repositories:
    repository_scan(printing=True)

if args.repositories_verbose:
    repository_scan(printing=True, verbose=True)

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

if args.sync:
    if not os.path.exists("repository_cache.toml"):
        print("Creating cache file")
        with open("repository_cache.toml", "w") as create_file:
            pass
    if args.sync not in repos:
        for repo in repos:
            repository_sync(repo)
    else:
        repository_sync(args.sync)

if args.version:
    with open("README.md") as readme:
        features = readme.read()
        features = features.split("<!--features-->")[1]
        features = features.split("<!--features_end-->")[0]
        print("                                       OTTD 1.0")
        print()
        print("                                       Features:")
        print("                      (current limitations are denoted by a ⭕️)")
        print(features)