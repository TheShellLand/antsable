# i3-config

Copies the i3 and i3blocks config files.

## Tasks

- Ensure i3 directory exists
- copy i3 config
- Ensure i3blocks directory exists
- copy i3blocks config
- Ensure .vnc directory exists
- copy vnc config

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/i3-config.yml
```

<!-- Generated from role contents. Edit freely. -->
