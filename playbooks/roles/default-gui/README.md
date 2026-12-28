# default-gui

Sets desktop defaults. Turns off screen blanking and sets the DPI.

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
- `nemo`
- `tigervnc`
- `pulseaudio`

## Usage

```shell
bash ansible.sh playbooks/default-gui.yml
```

<!-- Generated from role contents. Edit freely. -->
