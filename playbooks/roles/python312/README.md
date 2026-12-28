# python312

Installs Python 3.12 and pip.

Package: `python@3.12`

## Tasks

- python3 - Install python3.12
- python3 - Install python3-distutils
- python3 - Install python3-dev
- python3 - Install curl
- python3 - install pip
- set python3 as default
- show python version
- install pip

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `defaults`
- `brew`

## Usage

```yaml
- hosts: all
  roles:
    - python312
```

<!-- Generated from role contents. Edit freely. -->
