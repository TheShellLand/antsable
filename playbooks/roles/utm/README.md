# utm

Installs UTM, a VM app for macOS.

Package: `utm`

## Tasks

- SPICE Guest Tools and QEMU Drivers (Windows)

## Platforms

- MacOSX

## Defaults

- `url`: `https://github.com/utmapp/UTM/releases/latest/download/UTM.dmg`
- `mac_dmg`: `UTM.app`
- `mac_folder`: `UTM`
- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/utm.yml
```

<!-- Generated from role contents. Edit freely. -->
