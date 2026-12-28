# pip-installer

Helper role. Installs Python packages with pip.

## Tasks

- python3 -m pip install -U pip --break-system-packages
- python3 -m pip install -U {{ pip }} --user --break-system-packages
- python3 -m pip install -U {{ pip }} --break-system-packages

## Platforms

- pip

## Required variables

- `pip`

## Defaults

- `PIP_INSTALL`: `True`

## Uses roles

- `python3`

## Usage

```shell
bash ansible.sh playbooks/pip-installer.yml
```

<!-- Generated from role contents. Edit freely. -->
