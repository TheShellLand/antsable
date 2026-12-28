# docker

Installs Docker. Tries the official repo first. Lets the user run Docker.

Package: `docker`

## Tasks

- try official docker
- install docker engine to use native linux kernel
- install non-official docker
- allow user to run docker
- https://download.docker.com/linux/rhel/docker-ce.repo
- install docker
- move docker home
- add current user to docker group
- add user to docker group
- start docker
- test docker
- check
- daily docker cleanup

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `become_user`

## Defaults

- `docker_registry`: `docker.io`
- `DOCKER_USER`: `user`
- `url`: `https://desktop.docker.com/mac/main/arm64/Docker.dmg`
- `mac_dmg`: `Docker.dmg`
- `mac_folder`: `Docker`
- `mac_app`: `Docker.app`
- `BREW_INSTALL`: `False`

## Uses roles

- `pip-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `python3`
- `brew`
- `curl`
- `crontab`

## Usage

```shell
bash ansible.sh playbooks/ansible_awx.yml
bash ansible.sh playbooks/default-raspberrypi-setup.yml
bash ansible.sh playbooks/default-server-setup.yml
bash ansible.sh playbooks/docker-playbook.yml
bash ansible.sh playbooks/docker-reset-leave-images.yml
bash ansible.sh playbooks/docker-reset.yml
bash ansible.sh playbooks/docker.yml
bash ansible.sh playbooks/k8s_master_install.yml
```

<!-- Generated from role contents. Edit freely. -->
