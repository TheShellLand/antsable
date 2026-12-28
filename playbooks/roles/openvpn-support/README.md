# openvpn-support

Collects OpenVPN troubleshooting info. Shows NAT rules, IP forwarding and interfaces.

## Tasks

- support 1
- openvpn support
- support 2
- iptables
- support 3
- iptables -t nat -A POSTROUTING -o wlan0 -j MASQUERADE
- check
- support 4
- check iptables
- support5
- set iptables

## Platforms

- Debian

## Uses roles

- `docker-disable-service`
- `docker-enable-service`
- `reboot`

## Usage

```shell
bash ansible.sh playbooks/openvpn-support.yml
```

<!-- Generated from role contents. Edit freely. -->
