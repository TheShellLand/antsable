# mas-installer

Helper role. Installs an app from the Mac App Store.

## Tasks

- mas search {{ MAS_PACKAGE }}
- mas lucky {{ MAS_PACKAGE }}
- mas upgrade {{ MAS_PACKAGE }}
- mas search {{ MAS_ID }}
- mas install {{ MAS_ID }}
- mas upgrade {{ MAS_ID }}

## Platforms

- mas

## Defaults

- `MAS_INSTALL`: `True`

## Uses roles

- `mas`

## Usage

```yaml
- hosts: all
  roles:
    - mas-installer
```

<!-- Generated from role contents. Edit freely. -->
