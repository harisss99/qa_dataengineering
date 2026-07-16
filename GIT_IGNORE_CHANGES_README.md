# Git Ignore Changes

This directory contains scripts to help you ignore changes to specific files in Git without removing them from the repository.

## Problem

The `config_variables.yml` file and report files in the `reports` directory should not be shown as modified when making a commit because they will never be pushed to the remote repository. However, these files are already tracked by Git, so simply adding them to `.gitignore` won't prevent Git from showing them as modified.

## Solution

We've updated the `.gitignore` file to prevent new files from being tracked, but for files that are already tracked, we need to use the `git update-index --assume-unchanged` command. The scripts in this directory automate this process.

## Scripts

### Windows Batch Script

To use the batch script:

1. Open a command prompt in this directory
2. Run `git_ignore_changes.bat`

```
git_ignore_changes.bat
```

### PowerShell Script

To use the PowerShell script:

1. Open PowerShell in this directory
2. Run `.\git_ignore_changes.ps1`

```powershell
.\git_ignore_changes.ps1
```

## Reverting Changes

If you need to start tracking changes to these files again, you can use the following Git commands:

```
git update-index --no-assume-unchanged config_variables.yml
git update-index --no-assume-unchanged reports\*.html
```

## Note

If you add new report files after running these scripts, you may need to run the scripts again to ignore changes to the new files.