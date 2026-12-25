# OTTD - A CLI OpenTTD manager
### OTTD is a utility to manage your OpenTTD versions and configurations from the console:
### Platform support:
- Windows: ❌ (coming soon)
- macOS: ✅
- Linux: ✅
### No builds are available for now, however you can clone the repository and run the python scripts instead (scroll down for instructions)
### Planned features (TO-DO list):
```
✅ - complete
⏳ - WIP
❌ - planned
```

<!--features-->
- ✅ Downloading and installing OpenTTD official and community-made versions
    - ✅ Support for zip & tar.xz archives
    - ❌ Support for automatic dmg installations
- ✅ Launching OpenTTD versions
    - ❌ Support for launching them from spotlight (Mac) or the start menu (Windows/Linux)
- ✅ Uninstalling OpenTTD versions
    - ❌ Support for uninstalling them from the storage menu in settings (Mac) or the start menu (Windows/Linux)
- ❌ Instancing OpenTTD options and BaNaNaS content
- ❌ Browsing BaNaNaS and managing its content through the terminal
- ⏳ Repository system
    - ✅ Configuration file for repositories
        - ❌ A scripting language for the repository configuration file, allowing for finer control over which versions are fetched
    - ✅ CDN repositories (e.g. the official OpenTTD repo)
    - ⏳ GitHub repositories (e.g. jgrpp)
    - ❌ Fetching information on OpenTTD versions (i.e. their changelog)
- ⏳ Publishing the app
    - ⏳ An automated setup and updater script
        - ❌ Automated MIDI playback setup for linux
        - ⏳ Updater for all of the project's files with options for either releases or cloning from upstream
    - ❌ Support for installing/updating from uv
    - ❌ Man file for Linux
- ✅ Config support
    - ✅ Config file
    - ❌ Translation to other languages
    - ❌ Crowdin
<!--features_end-->

### Installation instructions
```bash
git clone https://github.com/MacToxa/ottd
# you might have to create a virtual environment
pip install requests toml pygithub
cd ottd
python ottd.py
```