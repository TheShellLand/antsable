# easy-rsa

Installs easy-rsa, a tool for managing a certificate authority.

Package: `easy-rsa`

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```yaml
- hosts: all
  roles:
    - easy-rsa
```

<!-- Generated from role contents. Edit freely. -->
