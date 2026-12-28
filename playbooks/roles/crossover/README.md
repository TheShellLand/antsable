# crossover

Installs CrossOver. Can build clang and wine from source.

Package: `crossover`

## Tasks

- reset trial by deleting plist?
- build clang
- build wine

## Platforms

- Debian
- MacOSX
- RedHat
- source-mac

## Required variables

- `PATH`
- `shell`

## Defaults

- `FROM_SOURCE`: `False`

## Uses roles

- `brew-installer`
- `defaults`
- `brew`
- `tar`
- `bison`

## Usage

```shell
bash ansible.sh playbooks/crossover.yml
```

<!-- Generated from role contents. Edit freely. -->
