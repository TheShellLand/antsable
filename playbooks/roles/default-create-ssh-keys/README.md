# default-create-ssh-keys

## Tasks

- Ensure .ssh directory exists for the remote user
- Generate an OpenSSH keypair on the *Ansible Controller*
- Add the *public* key to the target host's authorized_keys
- fetch ssh keys from remote server

## Platforms

- Debian
- MacOSX
- RedHat
- Ubuntu

## Required variables

- `generated_key`

## Defaults

- `BREW_INSTALL`: `True`

## Uses roles

- `brew-installer`
- `mac-installer`
- `apt-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/default-create-ssh-keys.yml
bash ansible.sh playbooks/default-server-setup.yml
```

<!-- Generated from role contents. Edit freely. -->
