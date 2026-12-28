# rancher

Deploys Rancher on a Kubernetes cluster built with RKE.

## Tasks

- delete ~/.kube
- create ~/.kube
- rke - Create rke template with external TLS
- rke - Create rke template without external TLS
- rke - Create cluster
- kubectl - Make kubeconfig file default
- kubectl - Copy kubeconfig locally
- letsencrypt - production
- letsencrypt - staging
- cert-manager - Create namespace ({{ CERT_MANAGER_NAMESPACE }})
- cert-manager - Install with regular manifests ({{ CERT_MANAGER_VERSION }})
- cert-manager - Install with helm 3 ({{ CERT_MANAGER_VERSION }})
- cert-manager - Wait for cert-manager
- cert-manager - Get pods
- cert-manager - Create ACME ({{ ACME_ISSUER_TYPE }})
- cert-manager - Install ACME Issuer
- rancher - Add rancher helm ({{ RANCHER_VERSION }})
- rancher - Create rancher namespace ({{ RANCHER_NAMESPACE }})
- rancher - Install Rancher with External TLS
- rancher - Install Rancher with Letsencrypt
- rancher - Install Rancher
- rancher - Scale rancher to ({{ RANCHER_REPLICAS }})
- rancher - Wait for rancher

## Required variables

- `PROD`
- `LETSENCRYPT`

## Defaults

- `NODE_PUBLIC_ADDRESS`: `{{ inventory_hostname }}`
- `NODE_USER`: `{{ ansible_env.USER }}`
- `node_role`: `controlplane, worker, etcd`
- `LOCAL_CLUSTER_NAME`: `{{ ansible_hostname }}`
- `USING_EXTERNAL_TLS`: `False`
- `kubernetes_cluster_yaml`: `rancher-cluster.yaml`
- `user_home`: `{{ ansible_env.HOME }}`
- `kube_home`: `{{ user_home }}/.kube`
- `kubeconfig`: `{{ kube_home }}/config`
- `kubeconfig_yaml`: `kube_config_{{ kubernetes_cluster_yaml }}`
- `CERT_MANGER_HELM_INSTALL`: `True`
- `CERT_MANAGER_VERSION`: `v0.13.1`
- `CERT_MANAGER`: `cert-manager.yaml`
- `CERT_MANAGER_NAMESPACE`: `cert-manager`
- `acme_issuer_yaml`: `acme-issuer.yaml`
- `acme_account_key`: `acme-issuer-account-key`
- `ACME_ISSUER_TYPE`: `ClusterIssuer`
- `ACME_SERVICE_TYPE`: `NodePort`
- `ADMIN_EMAIL`: `root@localhost`
- `RANCHER_VERSION`: `latest`
- `RANCHER_NAMESPACE`: `cattle-system`
- `RANCHER_HOSTNAME`: `{{ inventory_hostname }}`
- `RANCHER_REPLICAS`: `1`

## Files

- `templates/cert-manager-acme.yaml`
- `templates/k8s_rancher_with_external_tls.yaml`
- `templates/k8s_rancher_with_no_external_tls.yaml`

## Usage

```shell
bash ansible.sh playbooks/rancher.yml
```

<!-- Generated from role contents. Edit freely. -->
