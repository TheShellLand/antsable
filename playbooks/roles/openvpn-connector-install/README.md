# openvpn-connector-install

Installs the OpenVPN CloudConnexa connector. Then reboots.

## Tasks

- delete sessions
- delete configs
- run deconstructed install script
- openvpn-connector-setup --version
- openvpn-connector-setup --force --token

## Platforms

- Debian

## Required variables

- `OPENVPN_CONNECTOR_TOKEN`

## Uses roles

- `defaults`
- `openvpn-connector-config`

## Files

- `files/openvpn-start-nftables.sh`
- `files/ubuntu_22_04.sh`
- `files/ubuntu_24_04.sh`
- `files/usr`

## Usage

```shell
bash ansible.sh playbooks/openvpn-connector-install.yml
```

<!-- Generated from role contents. Edit freely. -->
