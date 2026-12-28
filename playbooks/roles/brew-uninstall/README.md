# brew-uninstall

Uninstalls Homebrew.

## Tasks

- {{ ARCH }} /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/uninstall.sh)"

## Platforms

- MacOSX

## Required variables

- `ARCH`

## Uses roles

- `defaults`
- `brew`

## Usage

```shell
bash ansible.sh playbooks/brew-uninstall.yml
```

<!-- Generated from role contents. Edit freely. -->
