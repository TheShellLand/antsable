# readyup

Sets up a new machine. Installs packages, agent tools, Playwright and a desktop.

## Tasks

- Install Missing Packages
- AGENT
- PLAYWRIGHT
- GUI
- KEEPASS
- CHROME
- MEDIA
- CODING
- DESKTOP
- WORK
- BRAVE
- PHOTOGRAPHY
- GAMING
- Lutris - repo
- Lutris
- Wine i386 architecture
- Wine apt key
- Wine repo
- Wine staging
- Peek screen recorder
- green-recorder
- Veracrypt ppa
- Veracrypt
- Virtualbox
- kvm - qemu-kvm
- kvm - libvirt-clients
- kvm - libvirt-daemon-system
- kvm - virtinst
- kvm - bridge-utils
- kvm - cpu-checker
- kvm - virt-manager
- Vagrant
- Discord
- OBS-Studio ppa
- obs-studio
- Pycharm
- Chrome
- Install missing dependencies
- Visual Studio Code
- temp install
- Update cache
- everything else

## Platforms

- Debian-agent
- Debian-all
- Debian-raspberrypi
- Debian-server
- Debian-serverlite
- Debian-superlite
- Debian
- MacOSX-dev
- MacOSX-light
- MacOSX-lite
- MacOSX

## Required variables

- `DESKTOP`
- `WORK`
- `WORK_LITE`
- `AGENT`
- `PLAYWRIGHT`
- `GUI`
- `KEEPASS`
- `CHROME`
- `MEDIA`
- `CODING`
- `BRAVE`
- `PHOTOGRAPHY`
- `GAMING`
- `SERVER`
- `SERVER_LITE`
- `SERVER_SUPER_LITE`
- `RASPBERRYPI`
- `themes`
- `extensions`
- `readyup`
- `icons`

## Defaults

- `install`: `/tmp/readyup`

## Uses roles

- `pi-agent`
- `docker`
- `sqlite3-vec`
- `ping`
- `vim`
- `tmux`
- `git`
- `playwright`
- `default-gui`
- `default-vnc`
- `default-shell`
- `nemo`
- `gthumb`
- `keepassxc`
- `chrome`
- `apt-installer`
- `neovim`
- `curl`
- `rsync`
- `python3`
- `gcc`
- `rclone`
- `apt-clean`
- `horizon-client`
- `brave`
- `pycharm`
- `darktable`
- `kdenlive`
- `gimp`
- `audacity`
- `pass`
- `redshift`
- `htop`
- `wget`
- `tailscale`
- `brew`
- `gpg`
- `vscode`
- `hiddenbar`
- `amphetamine`
- `google-drive`
- `radare2`
- `xcode`
- `steam`
- `vlc`
- `veracrypt`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/readyup-agents.yml
bash ansible.sh playbooks/readyup-dev.yml
bash ansible.sh playbooks/readyup-docker-gui.yml
bash ansible.sh playbooks/readyup-docker.yml
bash ansible.sh playbooks/readyup-mac.yml
bash ansible.sh playbooks/readyup.yml
```

<!-- Generated from role contents. Edit freely. -->
