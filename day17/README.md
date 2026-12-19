# Day 17 - Docker Hub and Image Publishing

## Objective

Automatically publish a tested Docker image
using GitHub Actions.

## Technologies

- Docker
- Docker Hub
- GitHub Actions
- Bash
- Flask
- Pytest

## Pipeline stages

1. Checkout source code
2. Install dependencies
3. Run automated tests
4. Build Docker image
5. Execute smoke test
6. Authenticate to Docker Hub
7. Tag the image
8. Publish the image

## Image tags

- 1.0
- latest
- Git commit SHA

## Security

Docker Hub credentials are stored
in GitHub Actions secrets.

Publishing is restricted to successful
default-branch push workflows.

## Troubleshooting

Problem:

Root cause:

Solution:

Verification:
