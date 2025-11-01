# PowerShell script to push to GitHub
# Run this after creating the repo on GitHub

$repoName = "brotint-browser-script"
$username = Read-Host "Enter your GitHub username"

if ([string]::IsNullOrWhiteSpace($username)) {
    Write-Host "Error: GitHub username is required"
    exit 1
}

Write-Host "Setting up remote for repository: $repoName" -ForegroundColor Green

# Add remote
git remote add origin "https://github.com/$username/$repoName.git"

# Check if remote was added
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Remote added successfully" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next step: Push your code with:" -ForegroundColor Yellow
    Write-Host "  git push -u origin main" -ForegroundColor Cyan
} else {
    Write-Host "Remote might already exist. Checking..." -ForegroundColor Yellow
    git remote -v
}

