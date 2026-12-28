# mac-installer

Helper role. Installs a macOS app from a dmg, pkg or zip.

## Tasks

- dmg
- check {{ mac_app }}
- dmg {{ url }}
- installing {{ mac_dmg }}
- pkg
- pkg {{ url }}
- installing {{ mac_pkg }}
- zip
- zip {{ url }}

## Platforms

- MacOSX

## Required variables

- `BREW_INSTALL`

## Uses roles

- `defaults`

## Usage

```shell
bash ansible.sh playbooks/mac-installer.yml
```

<!-- Generated from role contents. Edit freely. -->
