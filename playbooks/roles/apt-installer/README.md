# apt-installer

Helper role. Installs `package` with apt if it is not installed yet.

## Tasks

- check {{ package }}
- install {{ deb }}
- install {{ package }}
- apt clean

## Defaults

- `APT_INSTALL`: `True`

## Usage

```shell
bash ansible.sh playbooks/apt-installer.yml
```

<!-- Generated from role contents. Edit freely. -->
