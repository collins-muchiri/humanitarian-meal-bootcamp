# Publish the complete local package to the existing GitHub repository

The repository already exists. Run this script from the extracted package folder on a Windows computer with Git, GitHub CLI and an authenticated GitHub session.

The script clones the existing main branch, copies the complete local package into that clone, commits the missing and updated files, pushes to GitHub, and reapplies the repository description and topics.

## Before running

- Extract the complete repository ZIP.
- Install Git.
- Install GitHub CLI from https://cli.github.com/.
- Authenticate with `gh auth login` using the account `collins-muchiri`.
- Keep the synthetic training data. Never add real beneficiary data.

## Run

Open PowerShell in the extracted project folder and run:

```powershell
.\scripts\publish_to_github.ps1
```

The script targets the existing repository and does not attempt to create a second repository. It merges the local package into a fresh clone of the existing main branch before pushing.

