# elasticsearch

Runs Elasticsearch in Docker.

Package: `elasticsearch`

## Tasks

- {{ image }}
- docker exec {{docker_name}} chown -R elasticsearch:elasticsearch /usr/share/elasticsearch/data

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
bash ansible.sh playbooks/elasticsearch.yml
```

<!-- Generated from role contents. Edit freely. -->
