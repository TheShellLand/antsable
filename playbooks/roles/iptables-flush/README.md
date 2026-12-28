# iptables-flush

Flushes all iptables rules. Sets policies to ACCEPT first to avoid lockout.

## Tasks

- flush iptables v4
- flush iptables v6

## Platforms

- Debian

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-setup-firewall-local.yml
bash ansible.sh playbooks/openvpn-server-setup-firewall.yml
```

<!-- Generated from role contents. Edit freely. -->
