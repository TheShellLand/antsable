# rancher-docker-simple

Runs Rancher in Docker. Deletes old data first.

## Tasks

- delete data
- delete volume
- rancher data
- delete rancher
- run rancher
- get boostrap password

## Defaults

- `DOCKER_NAME`: `rancher_server`
- `DOCKER_VERSION`: `latest`
- `RANCHER_DATA`: `rancher-data`
- `DELETE_DATA`: `False`

## Uses roles

- `docker`

## Usage

```shell
bash ansible.sh playbooks/rancher-docker-simple.yml
```

<!-- Generated from role contents. Edit freely. -->
