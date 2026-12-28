# pycharm

Installs PyCharm.

Package: `pycharm`

## Tasks

- Pycharm

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `INSTALL_BREW`: `False`
- `url`: `https://download-cdn.jetbrains.com/python/pycharm-community-2021.3-aarch64.dmg`
- `mac_dmg`: `pycharm.dmg`
- `mac_folder`: `PyCharm CE`
- `mac_app`: `PyCharm CE.app`
- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `defaults`
- `brew`
- `snap`

## Usage

```shell
bash ansible.sh playbooks/pycharm.yml
```

<!-- Generated from role contents. Edit freely. -->
