# redshift

Installs Redshift. Sets the screen color temperature.

Package: `redshift`

## Tasks

- set temperature
- reset temperature

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `REDSHIFT_TEMPERATURE`: `3500`
- `REDSHIFT_RESET`: `False`
- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/redshift.yml
```

<!-- Generated from role contents. Edit freely. -->
