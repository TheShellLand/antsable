# crontab-reboot-firewall

Clones the exo repo. Adds a reboot cron job that starts the OpenVPN nftables firewall.

## Tasks

- clone exo
- check exists
- enable firewall for openvpn
- update git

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
