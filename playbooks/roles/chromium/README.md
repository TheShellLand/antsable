# chromium

Installs the Chromium browser.

Package: `chromium-browser`

## Platforms

- Debian
- MacOSX
- RedHat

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

```yaml
- hosts: all
  roles:
    - chromium
```

<!-- Generated from role contents. Edit freely. -->
