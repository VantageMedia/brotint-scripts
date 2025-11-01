# GitHub Setup Instructions

Your local git repository is ready! Follow these steps to connect it to GitHub.

## Option 1: Using GitHub Website (Easiest)

### Step 1: Create Repository on GitHub
1. Go to https://github.com/new
2. Repository name: `postbridge-api-integration` (or any name you prefer)
3. Description: "Post-Bridge API integration suite with comprehensive explorer"
4. **Keep it PRIVATE** (recommended) or Public - your choice
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

### Step 2: Connect Your Local Repository

After creating the repo, GitHub will show you commands. Use these:

```bash
cd "C:\Users\thelo\OneDrive\Desktop\Brotint Social Media scripts"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name.

## Option 2: Using GitHub CLI (if installed)

```bash
# Install GitHub CLI if you haven't: winget install GitHub.cli

# Authenticate
gh auth login

# Create repo and push
gh repo create postbridge-api-integration --private --source=. --remote=origin --push
```

## Option 3: SSH (if you have SSH keys set up)

```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

## Troubleshooting

### If you get authentication errors:
- Use a Personal Access Token instead of password
- Generate one at: https://github.com/settings/tokens
- Use token as password when prompted

### If branch name is different:
```bash
git branch -M main  # Ensure you're on 'main'
git push -u origin main
```

## After Connecting

Once connected, you can:
- View your code on GitHub
- Clone it elsewhere
- Collaborate with others
- Use GitHub Actions for CI/CD

Your `.env` file with API keys is already in `.gitignore` and won't be pushed! ✅

