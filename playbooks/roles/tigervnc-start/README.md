# tigervnc-start

Starts the TigerVNC server.

Package: `tigervnc-standalone-server`

## Tasks

- start vncserver
- start vncserver on all ports
- clone repo
- update repo
- start tigervnc server

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`
- `TIGERVNC_LISTEN_ALL`: `False`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`
- `crontab`

## Usage

```shell
bash ansible.sh playbooks/tigervnc-start.yml
```

<!-- Generated from role contents. Edit freely. -->
