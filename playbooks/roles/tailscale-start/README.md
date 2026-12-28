# tailscale-start

Starts and enables tailscaled.

Package: `tailscale`

## Tasks

- Start and enable the tailscaled service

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
- `tailscale`

## Usage

```shell
bash ansible.sh playbooks/tailscale-start.yml
```

<!-- Generated from role contents. Edit freely. -->
