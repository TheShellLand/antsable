# openvpn-server-setup

Sets up an OpenVPN server and its certificate authority.

## Tasks

- RESET
- Check if directory exists
- Task to run only if directory exists
- first initialization
- make-cadir /etc/openvpn/easy-rsa
- Initialize and build the Certificate Authority (CA) init-pki
- Initialize and build the Certificate Authority (CA) build-ca
- Generate Server Certificate and Key gen-req
- Generate Server Certificate and Key sign-req
- Generate Diffie-Hellman Parameters
- Generate TLS Authentication Key
- Copy Certificates and Keys to /etc/openvpn/
- copy openvpn config
- Configure the Server
- validate server config
- Start and Enable the OpenVPN Service
- clone repo
- update repo
- enable cronjob firewall for openvpn

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `RESET`: `False`
- `TEST_CONFIG`: `False`
- `BREW_INSTALL`: `True`

## Uses roles

- `openvpn-server-log`
- `brew-installer`
- `mac-installer`
- `apt-installer`
- `openvpn`
- `iptables-defaults`
- `iptables-enable-forwarding`
- `iptables-rule-accept-ssh`
- `iptables-rule-accept-openvpn`
- `iptables-rule-drop-all`
- `iptables-save`

## Files

- `files/etc`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-setup.yml
```

<!-- Generated from role contents. Edit freely. -->
