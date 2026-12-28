# default-dns-servers

Sets the host's DNS servers. Restarts systemd-resolved.

## Tasks

- Copy a single file from local to remote
- Restart systemd-resolved service
- show /etc/resolv.conf

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`

## Files

- `files/etc`

## Usage

```shell
bash ansible.sh playbooks/default-dns-servers.yml
```

<!-- Generated from role contents. Edit freely. -->
