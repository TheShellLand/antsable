# wine-staging

Installs Wine staging.

Package: `wine-staging`

## Tasks

- Wine i386 architecture
- Wine apt key
- Wine repo
- Wine - fix libfaudio0
- Wine staging
- Wine fonts
- create wine 64 bit prefix
- {{ BREW }} tap homebrew/cask-versions

## Platforms

- Debian
- MacOSX
- RedHat

## Required variables

- `BREW`

## Defaults

- `NO_QUARANTINE`: `True`

## Uses roles

- `brew-installer`
- `defaults`
- `brew`
- `xquartz`
- `windows-fonts`

## Usage

```shell
bash ansible.sh playbooks/wine-staging.yml
```

<!-- Generated from role contents. Edit freely. -->
