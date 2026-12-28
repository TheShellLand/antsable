# hypervisor

Tunes a host to run VMs. Sets bridge sysctls and system limits.

## Tasks

- Disable iptables Filtering on Bridge Devices - net.bridge.bridge-nf-call-ip6tables
- Disable iptables Filtering on Bridge Devices - net.bridge.bridge-nf-call-iptables
- Disable iptables Filtering on Bridge Devices - net.bridge.bridge-nf-call-arptables
- Fix for Linux open files count - fs.inotify.max_queued_events
- Fix for Linux open files count - fs.inotify.max_user_instances
- Fix for Linux open files count - fs.inotify.max_user_watches
- Fix for Linux open files count - vm.max_map_count
- Fix for Linux limits -  *  soft  nofile
- Fix for Linux limits -  * hard  nofile
- Fix for Linux limits -  root  soft  nofile
- Fix for Linux limits -  root  hard  nofile
- Fix for Linux limits -  * soft  memlock
- Fix for Linux limits -  * hard  memlock

## Usage

```shell
bash ansible.sh playbooks/hypervisor.yml
```

<!-- Generated from role contents. Edit freely. -->
