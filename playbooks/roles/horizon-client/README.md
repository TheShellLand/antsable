# horizon-client

Installs the VMware Horizon client.

## Tasks

- fix packages
- install horizon client
- fix locales
- fix localtime

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `pip-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/horizon-client.yml
```

<!-- Generated from role contents. Edit freely. -->
