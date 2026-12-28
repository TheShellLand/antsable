# default-vnc

Sets VNC desktop defaults. Turns off screen blanking and sets the DPI.

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `xset-disable-screen-off`
- `xrdb`
- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`
- `i3`
- `tigervnc`
- `tigervnc-start`

## Usage

```yaml
- hosts: all
  roles:
    - default-vnc
```

<!-- Generated from role contents. Edit freely. -->
