# openvpn

Installs OpenVPN.

Package: `openvpn`

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `brew`
- `easy-rsa`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-setup-firewall.yml
bash ansible.sh playbooks/openvpn.yml
bash ansible.sh playbooks/openvpn_lxc.yml
bash ansible.sh playbooks/ubuntu-readyup-lxc.yml
```

<!-- Generated from role contents. Edit freely. -->
