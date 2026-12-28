# iptables-rule-accept-openvpn

## Tasks

- configure iptables v4
- configure iptables v6

## Platforms

- Debian

## Required variables

- `interface`

## Uses roles

- `iptables-save`
- `iptables-show-rules`
- `ip-default-interface`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-setup-firewall-local.yml
bash ansible.sh playbooks/openvpn-server-setup-firewall.yml
```

<!-- Generated from role contents. Edit freely. -->
