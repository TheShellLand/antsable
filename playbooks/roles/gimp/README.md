# gimp

Installs GIMP, an image editor.

Package: `gimp`

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `url`: `https://ftp.snt.utwente.nl/pub/software/gimp/gimp/v2.10/osx/gimp-2.10.22-x86_64-1.dmg`
- `mac_dmg`: `gimp.dmg`
- `mac_folder`: `GIMP 2.10 Install`
- `mac_app`: `GIMP-2.10.app`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/gimp.yml
bash ansible.sh playbooks/ubuntu-readyup-lxc.yml
```

<!-- Generated from role contents. Edit freely. -->
