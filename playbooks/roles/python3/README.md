# python3

Installs Python 3. Makes it the default `python`.

Package: `python3`

## Tasks

- set python3 as default
- show python version

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `defaults`
- `brew`
- `curl`

## Usage

```shell
bash ansible.sh playbooks/jupyter.yml
bash ansible.sh playbooks/python3-default.yml
bash ansible.sh playbooks/python3.yml
```

<!-- Generated from role contents. Edit freely. -->
