# blender

Installs Blender, a 3D creation suite.

Package: `blender`

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `BREW_INSTALL`: `True`
- `url`: `https://ftp.nluug.nl/pub/graphics/blender/release/Blender2.91/blender-2.91.0-macOS.dmg`
- `mac_dmg`: `blender.dmg`
- `mac_folder`: `Blender`
- `mac_app`: `Blender.app`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `brew`

## Usage

```shell
bash ansible.sh playbooks/blender.yml
```

<!-- Generated from role contents. Edit freely. -->
