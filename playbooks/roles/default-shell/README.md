# default-shell

Placeholder for setting the default shell. The Debian task is commented out.

## Platforms

- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`

## Usage

```yaml
- hosts: all
  roles:
    - default-shell
```

<!-- Generated from role contents. Edit freely. -->
