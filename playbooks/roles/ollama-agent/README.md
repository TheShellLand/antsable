# ollama-agent

Clones the ollama-agent repo. Builds it and adds a cron job.

Package: `ollama`

## Tasks

- clone repo
- update repo
- build ollama
- build ollama nightly

## Platforms

- Debian
- MacOSX
- RedHat

## Uses roles

- `brew-installer`
- `mac-installer`
- `defaults`

## Usage

```shell
bash ansible.sh playbooks/ollama-agent.yml
```

<!-- Generated from role contents. Edit freely. -->
