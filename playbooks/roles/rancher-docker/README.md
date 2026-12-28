# rancher-docker

Runs Rancher in Docker. Replaces the old container.

## Tasks

- Delete {{ RANCHER_SERVER }}_old
- Stop {{ RANCHER_SERVER }}
- Rename {{ RANCHER_SERVER }} {{ RANCHER_SERVER }}_old
- Deploy Rancher acme {{ RANCHER_SERVER }}
- Deploy Rancher
- delete Rancher
- Deploy Rancher PRIVILEGED
- docker ps
- docker logs

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu
- acme
- docker

## Required variables

- `ACME_DOMAIN`

## Defaults

- `RANCHER_SERVER`: `RANCHER_SERVER`
- `DOCKER_VERSION`: `latest`
- `FORCE`: `False`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `docker`

## Usage

```shell
bash ansible.sh playbooks/rancher-docker.yml
```

<!-- Generated from role contents. Edit freely. -->
