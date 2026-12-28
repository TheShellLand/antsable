# openvpn-server-client-revoke

Revokes an OpenVPN client.

## Tasks

- check for existing client
- client doesnt exist
- revoke client

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `CLIENT_NAME`: `client1`
- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `openvpn-server-client-list`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-client-revoke.yml
```

<!-- Generated from role contents. Edit freely. -->
