# iptables-defaults

Applies the default iptables rules for IPv4 and IPv6.

## Tasks

- configure iptables v4
- configure iptables v6

## Platforms

- Debian

## Uses roles

- `iptables-save`
- `iptables-show-rules`
- `iptables-flush`
- `iptables-enable-forwarding`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-setup-firewall-local.yml
bash ansible.sh playbooks/openvpn-server-setup-firewall.yml
```

<!-- Generated from role contents. Edit freely. -->
