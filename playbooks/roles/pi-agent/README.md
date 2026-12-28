# pi-agent

Clones pi-agent from GitHub. Installs it and copies its model config.

## Tasks

- clone https://github.com/TheShellLand/pi-agent.git
- install pi
- copy models.json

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
- `nodejs`

## Files

- `files/pi-install-force.sh`

## Usage

```shell
bash ansible.sh playbooks/pi-agent.yml
```

<!-- Generated from role contents. Edit freely. -->
