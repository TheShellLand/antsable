# iptables-rule-accept-vnc

Adds iptables rules to allow VNC.

## Tasks

- configure iptables v4
- configure iptables v6

## Platforms

- Debian

## Uses roles

- `iptables-save`
- `iptables-show-rules`
- `ip-default-interface`

## Usage

```yaml
- hosts: all
  roles:
    - iptables-rule-accept-vnc
```

<!-- Generated from role contents. Edit freely. -->
