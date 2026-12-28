# udp-gro-forwarding

Turns on UDP GRO forwarding. Adds a systemd service to keep it on.

## Tasks

- Ensure /usr/local/bin exists and is writable
- Create UDP optimization script
- Create systemd service for UDP optimization
- Reload systemd and enable the service

## Platforms

- Debian

## Usage

```shell
bash ansible.sh playbooks/udp-gro-forwarding.yml
```

<!-- Generated from role contents. Edit freely. -->
