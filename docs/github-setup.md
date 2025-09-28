# GitHub Repository Setup for CI/CD

This guide explains how to set up your GitHub repository to work with the CI/CD pipelines.

## Initial Setup

1. **Create a new repository on GitHub**
   - Go to https://github.com/new
   - Choose a name for your repository
   - Make it public or private as needed
   - Do NOT initialize with a README, .gitignore, or license

2. **Push your local repository to GitHub**
   ```bash
   git remote add origin https://github.com/your-username/your-repository-name.git
   git branch -M main
   git push -u origin main
   ```

## Required GitHub Settings

### Webhook & Services
No additional webhooks are required as GitHub Actions are used.

### Deploy Keys
No deploy keys are needed for the default setup.

## Required Secrets

To enable all CI/CD features, you need to set up the following secrets in your GitHub repository:

1. Go to your repository settings
2. Click on "Secrets and variables" → "Actions"
3. Click "New repository secret" to add each of the following:

### Essential Secrets

| Secret Name | Purpose | Required |
|-------------|---------|----------|
| `DOCKER_REGISTRY_TOKEN` | For pushing Docker images to registries other than GHCR | No (uses GITHUB_TOKEN by default) |

### Optional Secrets

| Secret Name | Purpose | Required |
|-------------|---------|----------|
| `DEPLOYMENT_SECRET` | For production deployment | No |

## Status Badges

The README.md includes a status badge for the CI/CD workflow. To make it work:

1. Update the badge URL in README.md:
   ```markdown
   [![CI/CD](https://github.com/your-username/your-repository-name/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/your-username/your-repository-name/actions/workflows/ci-cd.yml)
   ```
2. Replace `your-username` and `your-repository-name` with your actual GitHub username and repository name.

## Branch Protection Rules (Recommended)

For a production environment, consider setting up branch protection rules:

1. Go to your repository settings
2. Click on "Branches"
3. Click "Add rule" for the main branch
4. Recommended settings:
   - Require status checks to pass before merging
   - Require branches to be up to date before merging
   - Require linear history
   - Include administrators (optional but recommended)

## Environment Variables

The workflows use the following environment variables automatically provided by GitHub Actions:

- `GITHUB_TOKEN` - Automatically provided, used for pushing to GHCR
- `GITHUB_REPOSITORY` - The owner and repository name
- `GITHUB_REF` - The branch or tag ref that triggered the workflow

## Customizing for Your Environment

### Using a Different Docker Registry

To use a different Docker registry than GitHub Container Registry:

1. Update the registry in the `login` step in `.github/workflows/ci-cd.yml`
2. Change the image name prefix in the metadata step
3. Add the appropriate registry token secret

### Custom Deployment

To customize the deployment step for your specific infrastructure:

1. Modify the `deploy` job in `.github/workflows/ci-cd.yml`
2. Add appropriate secrets for your deployment target
3. Add deployment-specific steps (e.g., SSH deployment, cloud provider CLI setup)

## Monitoring Workflow Runs

Workflow runs can be monitored in the "Actions" tab of your GitHub repository:

1. Go to your repository on GitHub
2. Click on the "Actions" tab
3. Select the workflow you want to monitor
4. View details of specific runs

Each workflow will show:
- Status of each job
- Logs for each step
- Duration of the workflow
- Commit that triggered the workflow

## Troubleshooting

### Common Issues

1. **Docker build fails**
   - Check that all files referenced in the Dockerfile exist
   - Ensure the Dockerfile syntax is correct

2. **Tests fail in CI but pass locally**
   - Check that all environment variables are properly set in the workflow
   - Ensure the test database is properly configured

3. **Deployment fails**
   - Verify that all required secrets are set
   - Check the deployment logs for specific error messages

### Getting Help

If you encounter issues with the CI/CD setup:
1. Check the workflow logs for error messages
2. Verify all secrets are correctly set
3. Ensure your repository structure matches the expected layout
4. Consult the GitHub Actions documentation for specific features