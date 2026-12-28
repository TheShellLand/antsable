# openvpn-server-client-generate

Makes a new OpenVPN client config. Fetches it to the controller.

## Tasks

- check for existing client
- client exists
- Check if directory exists
- Task to run only if directory exists
- generate client keys
- create client ovpn {{ CLIENT_NAME }}
- copy client ovpn

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `SERVER_IP`
- `SERVER_PORT`
- `SERVER_PROTO`

## Defaults

- `CLIENT_NAME`: `client1`
- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`

## Usage

```shell
bash ansible.sh playbooks/openvpn-server-client-generate.yml
```

<!-- Generated from role contents. Edit freely. -->
