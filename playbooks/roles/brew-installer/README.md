# brew-installer

Helper role. Installs `package` with Homebrew, as a cask or a formula.

## Tasks

- {{ BREW }} tap {{ BREW_TAP }}
- {{ BREW }} install --force --cask {{ package }}
- {{ BREW }} upgrade --cask {{ package }}
- {{ BREW }} install --force {{ package }}
- {{ BREW }} upgrade {{ package }}
- {{ BREW }} link --overwrite {{ package }}
- {{ BREW }} install --force --cask --no-quarantine {{ package }}
- {{ BREW }} upgrade --cask --no-quarantine {{ package }}

## Platforms

- brew

## Required variables

- `BREW`
- `shell`

## Defaults

- `BREW_TAP`: `False`
- `BREW_INSTALL`: `True`
- `NO_QUARANTINE`: `False`

## Uses roles

- `brew`

## Usage

```shell
bash ansible.sh playbooks/brew-installer.yml
```

<!-- Generated from role contents. Edit freely. -->
