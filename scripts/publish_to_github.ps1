$ErrorActionPreference = "Stop"

$Repository = "collins-muchiri/humanitarian-meal-bootcamp"
$RepoUrl = "https://github.com/$Repository.git"
$Description = "A practical 20-day humanitarian MEAL boot camp with daily field simulations, facilitator guides, KoboToolbox exercises, synthetic datasets and competency-based assessment."
$Topics = @(
    "humanitarian",
    "meal",
    "monitoring-and-evaluation",
    "accountability",
    "learning",
    "humanitarian-training",
    "kobotoolbox",
    "project-based-learning",
    "east-africa"
)

function Stop-WithMessage([string]$Message) {
    Write-Error $Message
    exit 1
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Stop-WithMessage "Git is not installed. Install Git and reopen PowerShell."
}
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Stop-WithMessage "GitHub CLI is not installed. Install it from https://cli.github.com/."
}

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

gh auth status
if ($LASTEXITCODE -ne 0) {
    Stop-WithMessage "GitHub CLI is not authenticated. Run 'gh auth login' as collins-muchiri."
}

gh repo view $Repository *> $null
if ($LASTEXITCODE -ne 0) {
    Stop-WithMessage "The target repository was not found or is not accessible. Confirm access before publishing."
}

$WorkDir = Join-Path $env:TEMP "humanitarian-meal-bootcamp-publish"
if (Test-Path $WorkDir) {
    Remove-Item $WorkDir -Recurse -Force
}

git clone $RepoUrl $WorkDir
if ($LASTEXITCODE -ne 0) {
    Stop-WithMessage "Could not clone the existing repository."
}

# Copy the complete extracted package into the clone. Preserve the cloned .git directory.
$ExcludeDirs = @(".git", ".venv", "node_modules", "private_data", "real_beneficiary_data", "exports")
$Items = Get-ChildItem -LiteralPath $Root -Force | Where-Object { $ExcludeDirs -notcontains $_.Name }
foreach ($Item in $Items) {
    Copy-Item -LiteralPath $Item.FullName -Destination $WorkDir -Recurse -Force
}

git -C $WorkDir add --all
if ($LASTEXITCODE -ne 0) {
    Stop-WithMessage "Could not stage package files."
}

git -C $WorkDir diff --cached --quiet
$DiffCode = $LASTEXITCODE
if ($DiffCode -eq 1) {
    git -C $WorkDir config user.name "Muchiri Collins Kamama"
    git -C $WorkDir config user.email "83084745+collins-muchiri@users.noreply.github.com"
    git -C $WorkDir commit -m "docs: publish complete Humanitarian MEAL Boot Camp package"
    if ($LASTEXITCODE -ne 0) {
        Stop-WithMessage "Could not create the publication commit."
    }
} elseif ($DiffCode -ne 0) {
    Stop-WithMessage "Could not inspect the staged changes."
} else {
    Write-Host "The local package matches the remote repository. No file commit is required."
}

git -C $WorkDir push origin main
if ($LASTEXITCODE -ne 0) {
    Stop-WithMessage "Push failed. Review the Git output and repository permissions."
}

$TopicArgs = @()
foreach ($Topic in $Topics) {
    $TopicArgs += @("--add-topic", $Topic)
}
gh repo edit $Repository --description $Description @TopicArgs
if ($LASTEXITCODE -ne 0) {
    Write-Warning "Files were pushed, but repository About settings may need manual review."
}

Write-Host ""
Write-Host "Publication completed:" -ForegroundColor Green
gh repo view $Repository --web
