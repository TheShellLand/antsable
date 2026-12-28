# sudo-check

Checks that sudo works.

Package: `sudo`

## Tasks

- check sudo

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `defaults`

## Usage

```yaml
- hosts: all
  roles:
    - sudo-check
```

<!-- Generated from role contents. Edit freely. -->
