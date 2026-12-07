# OTTD - A CLI OpenTTD manager
### OTTD is a utility to manage your OpenTTD versions and configurations from the console:
### Platform support:
- Windows: ❌ (coming soon)
- macOS: ⏳ (partial, some things work but most features do not fully work because of permission shenanigans)
- Linux: ✅
### No builds are available for now, however you can clone the repository and run the python scripts instead (scroll down for instructions)
### Planned features:
```
✅ - complete
⏳ - WIP
❌ - planned

📖 - details
⭕️ - current limitations
```

<!--features-->
- ✅ Downloading and installing OpenTTD official and community-made versions
    - 📖 Uses either curl or wget for downloading (depending on which one is installed)
    - 📖 Supports tar.xz and zip formats for installing
- ✅ Launching OpenTTD versions
    - ⭕️ Currently does not work on macOS
- ✅ Uninstalling OpenTTD versions
    - ⭕️ Currently does not work on macOS
- ❌ Instancing OpenTTD options and BaNaNaS content
- ✅ Providing a configuration file for custom repositories
- ❌ Browsing BaNaNaS and managing its content through the terminal
- ⏳ Fetching information on OpenTTD versions (their changelog for example)
    - ⭕️ Currently only CDN repositories are supported for syncing and fetching
- ⏳ An automated setup and updater script
    - ⏳ Automated MIDI playback setup for OpenTTD for linux distros
    - ❌ Updater for all of the project's files with options for either releases or cloning from upstream
<!--features_end-->

### Installation instructions
```bash
git clone https://github.com/MacToxa/ottd
# you might have to create a virtual environment
pip install requests toml
cd ottd
python ottd.py
```
