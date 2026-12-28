# cron

Installs cron.

Package: `crontab`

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
    - cron
```

<!-- Generated from role contents. Edit freely. -->
