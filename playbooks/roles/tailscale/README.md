# tailscale

Installs Tailscale.

Package: `tailscale`

## Tasks

- install tailscale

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
- `curl`
- `iptables-enable-forwarding`
- `udp-gro-forwarding`

## Usage

```shell
bash ansible.sh playbooks/tailscale.yml
```

<!-- Generated from role contents. Edit freely. -->
