# openfaas

Deploys OpenFaaS on Kubernetes. Uses k3s or k3d and arkade.

## Tasks

- k3s - copy k3s kube config
- k3d - create cluster
- k3d - copy kubeconfig
- k3d - copy kubeconfig user
- k3d - fetch remote kubeconfig
- arkade - get kind
- arkade - create cluster
- arkade - install kubernetes dashboard
- arkade - install portainer
- arkade - info kubernetes-dashboard
- arkade - install openfaas
- arkade - install ingress-nginx
- arkade - install cert-manager
- arkade - install openfaas-ingress
- kubectl - get external IP
- openfaas - create internal trust secret
- openfaas - set github app config

## Required variables

- `EMAIL`
- `DOMAIN`
- `WEBHOOK_SECRET`

## Usage

```shell
bash ansible.sh playbooks/openfaas.yml
```

<!-- Generated from role contents. Edit freely. -->
