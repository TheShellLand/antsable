# brew-untap

Untaps all Homebrew taps. Then uninstalls Homebrew.

## Tasks

- {{ BREW }} tap | xargs {{ BREW }} untap -v
- {{ ARCH }} /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/uninstall.sh)"

## Platforms

- MacOSX

## Required variables

- `BREW`
- `ARCH`

## Uses roles

- `defaults`
- `brew`

## Usage

```yaml
- hosts: all
  roles:
    - brew-untap
```

<!-- Generated from role contents. Edit freely. -->
