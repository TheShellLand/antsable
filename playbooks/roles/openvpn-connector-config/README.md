# openvpn-connector-config

Clones antsable. Adds a cron job that applies OpenVPN iptables rules.

## Tasks

- clone antsable
- check exists
- install ansible
- enable openvpn iptables rules
- enable openvpn iptables rules check

## Platforms

- Debian

## Uses roles

- `iptables-enable-forwarding`
- `default-dns-servers`

## Usage

```shell
bash ansible.sh playbooks/openvpn-connector-config.yml
bash ansible.sh playbooks/openvpn-connector-enabled.yml
```

<!-- Generated from role contents. Edit freely. -->
