# chrome

Installs Google Chrome.

Package: `google-chrome`

## Tasks

- download
- install

## Platforms

- Debian
- MacOSX
- RedHat
- aarch64
- x86_64

## Defaults

- `url`: `https://dl.google.com/chrome/mac/universal/stable/CHFA/googlechrome.dmg`
- `mac_dmg`: `chrome.dmg`
- `mac_folder`: `Google Chrome`
- `mac_app`: `Google Chrome.app`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/chrome.yml
```

<!-- Generated from role contents. Edit freely. -->
