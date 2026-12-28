# raspberry-pi-imager

Installs Raspberry Pi Imager.

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `url`: `https://downloads.raspberrypi.org/imager/imager_latest.dmg`
- `mac_dmg`: `imager_1.8.5.dmg`
- `mac_folder`: `Raspberry Pi Imager`
- `mac_app`: `Raspberry Pi Imager.app`
- `BREW_INSTALL`: `False`

## Uses roles

- `apt-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/raspberry-pi-imager.yml
```

<!-- Generated from role contents. Edit freely. -->
