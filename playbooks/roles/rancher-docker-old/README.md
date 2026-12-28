# rancher-docker-old

Older version of `rancher-docker`.

## Tasks

- Delete {{ RANCHER_SERVER }}_old
- Stop {{ RANCHER_SERVER }}
- Rename {{ RANCHER_SERVER }} {{ RANCHER_SERVER }}_old
- Deploy Rancher acme {{ RANCHER_SERVER }}
- Deploy Rancher

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu
- acme
- docker

## Required variables

- `ACME`

## Defaults

- `RANCHER_SERVER`: `rancher_server`
- `DOCKER_VERSION`: `v2.3.5`
- `ACME_DOMAIN`: `{{ ansible_fqdn }}`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`

## Usage

```yaml
- hosts: all
  roles:
    - rancher-docker-old
```

<!-- Generated from role contents. Edit freely. -->
