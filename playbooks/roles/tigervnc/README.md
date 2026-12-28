# tigervnc

Sets up TigerVNC. Makes the VNC password file.

## Tasks

- Ensure .vnc directory exists
- generate password file

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `TIGERVNC_PASSWORD`

## Defaults

- `REBOOT`: `False`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `reboot`
- `brew-installer`
- `mac-installer`
- `defaults`
- `autocutsel`

## Usage

```shell
bash ansible.sh playbooks/tigervnc.yml
```

<!-- Generated from role contents. Edit freely. -->
