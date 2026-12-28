# neo4j

Runs Neo4j in Docker.

Package: `neo4j`

## Tasks

- {{ image }}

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
- `appHome`
- `appUser`

## Uses roles

- `defaults`
- `docker`

## Usage

```shell
bash ansible.sh playbooks/dev-ken.yml
bash ansible.sh playbooks/ivre.yml
bash ansible.sh playbooks/neo4j.yml
```

<!-- Generated from role contents. Edit freely. -->
