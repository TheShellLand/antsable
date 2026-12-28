# default-sudoers

Gives the user passwordless sudo.

## Tasks

- Allow user to run any commands - {{ ansible_facts['user_id'] }}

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
bash ansible.sh playbooks/default-raspberrypi-setup.yml
bash ansible.sh playbooks/default-server-setup.yml
```

<!-- Generated from role contents. Edit freely. -->
