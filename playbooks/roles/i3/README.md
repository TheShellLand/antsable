# i3

Installs i3. Makes it the default window manager.

Package: `i3`

## Tasks

- set i3 as default window manager

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `I3_DEFAULT_WINDOW_MANAGER`: `True`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `i3-config`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/i3.yml
```

<!-- Generated from role contents. Edit freely. -->
