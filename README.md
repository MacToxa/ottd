# OTTD - A CLI OpenTTD manager
### OTTD is a utility to manage your OpenTTD versions and configurations from the console:
### Platform support:
- Windows: ❌ (coming soon)
- macOS: ✅
- Linux: ✅
### No builds are available for now, however you can clone the repository and run the python scripts instead (scroll down for instructions)
### Planned features:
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
- ✅ Uninstalling OpenTTD versions
- ❌ Instancing OpenTTD options and BaNaNaS content
- ✅ Configuration file for repositories
- ❌ A scripting language for the repository configuration file, allowing for finer control over which versions are fetched
- ❌ Browsing BaNaNaS and managing its content through the terminal
- ⏳ Fetching information on OpenTTD versions (their changelog for example)
    - ✅ CDN repositories (e.g. the official OpenTTD repo)
    - ⏳ GitHub repositories (e.g. jgrpp)
    - ❌ Fetching information on OpenTTD versions (i.e. their changelog)
- ⏳ An automated setup and updater script
    - ⏳ Automated MIDI playback setup for linux
    - ⏳ Updater for all of the project's files with options for either releases or cloning from upstream
<!--features_end-->

### Installation instructions
```bash
git clone https://github.com/MacToxa/ottd
# you might have to create a virtual environment
pip install requests toml pygithub
cd ottd
python ottd.py
```