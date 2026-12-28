# snap

Enables snapd. Keeps only two old versions of each snap.

## Tasks

- enable snapd service
- minimal retain previous versions

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```yaml
- hosts: all
  roles:
    - snap
```

<!-- Generated from role contents. Edit freely. -->
