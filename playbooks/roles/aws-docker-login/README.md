# aws-docker-login

Logs Docker in to AWS ECR. Then pulls an image.

## Tasks

- aws login
- docker login
- docker pull image
- docker list

## Required variables

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`

## Defaults

- `REGION`: `us-east-1`
- `USERNAME`: `AWS`
- `PASSWORD_STDIN`: `True`

## Uses roles

- `defaults`
- `docker`

## Usage

```shell
bash ansible.sh playbooks/aws-docker-login.yml
```

<!-- Generated from role contents. Edit freely. -->
