# gpg

Installs GnuPG.

Package: `gnupg`

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `url`: `https://releases.gpgtools.org/GPG_Suite-2020.2.dmg`
- `mac_dmg`: `gpg.dmg`
- `mac_pkg`: `Install.pkg`
- `mac_folder`: `GPG Suite`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/gpg.yml
```

<!-- Generated from role contents. Edit freely. -->
