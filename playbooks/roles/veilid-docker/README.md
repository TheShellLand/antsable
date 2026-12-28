# veilid-docker

Builds the Veilid node Docker image.

## Tasks

- Git checkout https://github.com/TheShellLand/veilid-node-docker.git
- when not x86_64
- Git checkout https://github.com/TheShellLand/rust-docker.git
- build rust
- build veilid
- when is x86_64
- pull image
- run server
- logs
- docker ps

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `VEILID_DEBUG`: `False`

## Uses roles

- `apt-installer`
- `pip-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `docker`

## Usage

```shell
bash ansible.sh playbooks/veilid-docker.yml
```

<!-- Generated from role contents. Edit freely. -->
