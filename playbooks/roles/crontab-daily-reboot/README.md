# crontab-daily-reboot

Adds a cron job that reboots the host nightly.

## Tasks

- reboot nightly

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
- `crontab`

## Usage

```shell
bash ansible.sh playbooks/default-raspberrypi-setup.yml
bash ansible.sh playbooks/default-server-setup.yml
```

<!-- Generated from role contents. Edit freely. -->
