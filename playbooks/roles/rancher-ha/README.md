# rancher-ha

Deploys Rancher in high availability mode with RKE.

## Tasks

- rke - Create yaml with external TLS
- rke - Create yaml without external TLS
- rke - Create cluster
- kubectl - Make kubeconfig file default
- cert-manager - Set Letsencrypt production
- cert-manager - Set Letsencrypt staging
- cert-manager - Create namespace - {{ CERT_MANAGER_NAMESPACE }}
- cert-manager - Install {{ CERT_MANAGER_VERSION }} with regular manifests
- cert-manager - Install {{ CERT_MANAGER_VERSION }} with helm 3
- cert-manager - Wait for cert-manager
- cert-manager - Create ACME - {{ ACME_ISSUER_TYPE }}
- cert-manager - Install ACME Issuer
- rancher - Add rancher helm {{ RANCHER_VERSION }}
- rancher - Create rancher namespace - {{ RANCHER_NAMESPACE }}
- rancher - Install Rancher with Letsencrypt
- rancher - Install Rancher
- rancher - Scale rancher to {{ RANCHER_REPLICAS }}
- rancher - Wait for rancher

## Required variables

- `PROD`
- `LETSENCRYPT`

## Defaults

- `NODE_USER1`: `{{ ansible_env.USER }}`
- `NODE_USER2`: `{{ ansible_env.USER }}`
- `NODE_USER3`: `{{ ansible_env.USER }}`
- `node_role1`: `controlplane, worker, etcd`
- `node_role2`: `controlplane, worker, etcd`
- `node_role3`: `controlplane, worker, etcd`
- `USING_EXTERNAL_TLS`: `True`
- `kubernetes_cluster_yaml`: `rancher-cluster.yaml`
- `user_home`: `{{ ansible_env.HOME }}`
- `kube_home`: `{{ user_home }}/.kube`
- `kube_config_home`: `{{ kube_home }}/config`
- `kubeconfig`: `kube_config_{{ kubernetes_cluster_yaml }}`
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
- `RANCHER_HOSTNAME`: `{{ ansible_nodename }}`
- `RANCHER_REPLICAS`: `3`

## Files

- `templates/cert-manager-acme.yaml`
- `templates/k8s_rancher_with_external_tls.yaml`
- `templates/k8s_rancher_with_no_external_tls.yaml`

## Usage

```shell
bash ansible.sh playbooks/rancher-ha.yml
```

<!-- Generated from role contents. Edit freely. -->
