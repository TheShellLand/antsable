# crontab-reboot-sshreverseproxy

Clones the exo repo. Adds a reboot cron job that starts an SSH reverse proxy.

## Tasks

- clone exo
- check exists
- file missing
- enable reverse ssh proxy
- enable reverse ssh proxy check
- update git

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `REVERSE_PROXY_PORT`

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`
- `crontab`

## Usage

```shell
bash ansible.sh playbooks/default-raspberrypi-setup.yml
```

<!-- Generated from role contents. Edit freely. -->
