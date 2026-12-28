# raspberrypi-openvpn-healthcheck

Checks the network, nftables and the OpenVPN session on a Raspberry Pi.

## Tasks

- 1.1.1.1
- service nftables
- service openvpn3-session@CloudConnexa.service
- openvpn3-session@CloudConnexa.service logs

## Usage

```shell
bash ansible.sh playbooks/raspberrypi-openvpn-healthcheck.yml
```

<!-- Generated from role contents. Edit freely. -->
