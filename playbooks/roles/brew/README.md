# brew

Installs Homebrew on macOS. Supports Intel and Apple Silicon.

## Tasks

- {{ansible_facts.processor}} {{ansible_facts.machine}}
- x86_64
- brew
- arm64
- {{ARCH}} brew
- {{ BREW }} --version
- current user must have ownership: {{ lookup('env', 'USER') }}
- NONINTERACTIVE=1 {{ ARCH }} /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
- set up PATH
- daily brew update
- daily brew upgrade

## Platforms

- Apple Intel
- Apple Silicon
- MacOSX

## Defaults

- `BREW`: `brew`
- `BREW_INSTALL`: `True`

## Uses roles

- `defaults`

## Usage

```shell
bash ansible.sh playbooks/brew.yml
```

<!-- Generated from role contents. Edit freely. -->
