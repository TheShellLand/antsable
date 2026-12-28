# kibana

Runs Kibana in Docker.

Package: `kibana`

## Tasks

- {{ image }}
- chown -R 1000:1000 {{appHome if appHome is defined else ansible_env.HOME}}/data/kibana

## Platforms

- Apple Silicon
- MacOSX
- RedHat

## Required variables

- `image_name`
- `image_tag`
- `docker_registry`
- `image_path`
- `image`
- `docker_name`
- `elasticsearch_name`
- `appHome`
- `appUser`

## Uses roles

- `defaults`
- `docker`

## Usage

```shell
bash ansible.sh playbooks/dev-ken.yml
bash ansible.sh playbooks/kibana.yml
```

<!-- Generated from role contents. Edit freely. -->
