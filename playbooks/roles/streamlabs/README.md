# streamlabs

Installs Streamlabs Desktop.

Package: `streamlabs-obs`

## Platforms

- Debian
- MacOSX
- RedHat

## Defaults

- `BREW_INSTALL`: `False`
- `url`: `https://slobs-cdn.streamlabs.com/Streamlabs+Desktop-1.16.7-arm64.dmg`
- `mac_dmg`: `streamlabs.dmg`
- `mac_folder`: `Streamlabs Desktop 1.16.7-arm64`
- `mac_app`: `Streamlabs Desktop.app`

## Uses roles

- `apt-installer`
- `brew-installer`
- `mac-installer`
- `defaults`
- `brew`
- `rsync`

## Usage

```shell
bash ansible.sh playbooks/streamlabs.yml
```

<!-- Generated from role contents. Edit freely. -->
