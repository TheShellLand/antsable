# tailscale-connect

Connects the host to Tailscale. Can advertise an exit node and routes.

Package: `tailscale`

## Tasks

- connect
- connect with exit node
- connect with exit node and advertise local subnet {{ ROUTES }}

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `TAILSCALE_AUTH_KEY`
- `ROUTES`
- `TAILSCALE_ADVERTISE_EXIT_NODE`
- `ADVERTISE_ROUTES`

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
bash ansible.sh playbooks/tailscale-connect.yml
```

<!-- Generated from role contents. Edit freely. -->
