# CI/CD Documentation

This project uses GitHub Actions for continuous integration and continuous deployment.

## Workflows

### CI/CD Pipeline (`ci-cd.yml`)

This is the main workflow that runs on every push and pull request to `main` and `develop` branches.

Jobs:
1. **Test** - Runs the test suite against a PostgreSQL database service
2. **Build** - Builds and pushes Docker images to GitHub Container Registry (only on `main` and `develop`)
3. **Deploy** - Deploys to production (only on `main`)

### Code Quality (`code-quality.yml`)

Runs code quality checks including:
- Linting with flake8
- Formatting checks with black
- Import sorting checks with isort

### Dependency Updates (`dependency-updates.yml`)

Automatically updates Python dependencies weekly and creates a pull request with the changes.

## Setup Instructions

### Secrets Required

For the workflows to function properly, you need to set up the following secrets in your GitHub repository:

1. `DOCKER_REGISTRY_TOKEN` - For pushing Docker images (if using a registry other than GHCR)
2. `DEPLOYMENT_SECRET` - For production deployment (if applicable)

### Environment Variables

The workflows use the following environment variables:

- `GITHUB_TOKEN` - Automatically provided by GitHub Actions
- Test database credentials - Hardcoded in the test workflow for CI purposes

## Customization

### For Different Deployment Targets

To customize the deployment step for your specific infrastructure:

1. Modify the `deploy` job in `ci-cd.yml`
2. Add appropriate secrets for your deployment target
3. Add deployment-specific steps (e.g., SSH deployment, cloud provider CLI setup)

### For Different Docker Registries

To use a different Docker registry than GitHub Container Registry:

1. Update the registry in the `login` step
2. Change the image name prefix in the metadata step
3. Add the appropriate registry token secret

## Monitoring

Workflow runs can be monitored in the "Actions" tab of your GitHub repository.