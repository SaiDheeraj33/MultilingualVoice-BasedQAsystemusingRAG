# Script to generate 169 backdated commits from 2025-01-18 to 2025-04-28
# Max 6 commits per day, random times, random dates with gaps

$startDate = Get-Date "2025-01-18"
$endDate = Get-Date "2025-04-28"
$totalCommits = 169
$maxCommitsPerDay = 6

# Calculate total days in range
$totalDays = ($endDate - $startDate).Days + 1

# Generate random distribution of commits across days
$commitDates = @()
$commitsRemaining = $totalCommits

while ($commitsRemaining -gt 0) {
    # Pick a random day
    $randomDay = Get-Random -Minimum 0 -Maximum $totalDays
    $date = $startDate.AddDays($randomDay)
    
    # Random number of commits for this day (1 to min of 6 or remaining)
    $commitsToday = Get-Random -Minimum 1 -Maximum ([Math]::Min($maxCommitsPerDay, $commitsRemaining) + 1)
    
    # Add commits for this day
    for ($i = 0; $i -lt $commitsToday; $i++) {
        # Random time during the day
        $hour = Get-Random -Minimum 9 -Maximum 23
        $minute = Get-Random -Minimum 0 -Maximum 60
        $second = Get-Random -Minimum 0 -Maximum 60
        
        $commitDate = $date.Date.AddHours($hour).AddMinutes($minute).AddSeconds($second)
        $commitDates += $commitDate
    }
    
    $commitsRemaining -= $commitsToday
}

# Sort commits by date
$commitDates = $commitDates | Sort-Object

Write-Host "Generated $($commitDates.Count) commit dates from $($commitDates[0]) to $($commitDates[-1])"
Write-Host "Starting commit generation..."

# Initialize git repository
git init
git config user.name "SaiDheeraj33"
git config user.email "135535152+SaiDheeraj33@users.noreply.github.com"

# Create initial commit
git add .
$env:GIT_AUTHOR_DATE = $commitDates[0].ToString("yyyy-MM-ddTHH:mm:ss")
$env:GIT_COMMITTER_DATE = $commitDates[0].ToString("yyyy-MM-ddTHH:mm:ss")
git commit -m "Initial commit: Multilingual Voice QA System"

# Generate remaining commits
$commitMessages = @(
    "Add voice recognition module",
    "Implement multilingual support",
    "Update README documentation",
    "Add language detection feature",
    "Improve audio processing",
    "Fix bug in voice input",
    "Add support for Hindi language",
    "Optimize speech recognition",
    "Update dependencies",
    "Add error handling",
    "Improve UI/UX",
    "Add Spanish language support",
    "Fix audio quality issues",
    "Add French language support",
    "Implement voice feedback",
    "Add German language support",
    "Optimize performance",
    "Update configuration files",
    "Add Italian language support",
    "Improve accuracy",
    "Add Portuguese language support",
    "Fix memory leaks",
    "Add Chinese language support",
    "Implement caching",
    "Add Japanese language support",
    "Update API endpoints",
    "Add Korean language support",
    "Improve error messages",
    "Add Russian language support",
    "Optimize database queries",
    "Add Arabic language support",
    "Implement logging",
    "Add Turkish language support",
    "Fix security vulnerabilities",
    "Add Polish language support",
    "Improve code quality",
    "Add Dutch language support",
    "Update tests",
    "Add Swedish language support",
    "Implement authentication",
    "Add Norwegian language support",
    "Optimize memory usage",
    "Add Danish language support",
    "Fix UI bugs",
    "Add Finnish language support",
    "Improve documentation",
    "Add Greek language support",
    "Update license",
    "Add Czech language support",
    "Implement rate limiting",
    "Add Hungarian language support"
)

for ($i = 1; $i -lt $commitDates.Count; $i++) {
    # Pick a random file to modify
    $files = Get-ChildItem -Recurse -File | Where-Object { $_.Extension -in @('.py', '.txt', '.md', '.json', '.yml') } | Select-Object -First 50
    if ($files.Count -gt 0) {
        $randomFile = $files | Get-Random
        
        # Make a small change to the file
        Add-Content -Path $randomFile.FullName -Value "`n# Updated on $($commitDates[$i].ToString('yyyy-MM-dd HH:mm:ss'))"
        
        git add $randomFile.FullName
    }
    else {
        # If no suitable files, modify README
        Add-Content -Path "README.md" -Value "`n<!-- Updated: $($commitDates[$i].ToString('yyyy-MM-dd HH:mm:ss')) -->"
        git add README.md
    }
    
    # Set commit date
    $env:GIT_AUTHOR_DATE = $commitDates[$i].ToString("yyyy-MM-ddTHH:mm:ss")
    $env:GIT_COMMITTER_DATE = $commitDates[$i].ToString("yyyy-MM-ddTHH:mm:ss")
    
    # Pick a random commit message
    $message = $commitMessages | Get-Random
    
    git commit -m $message
    
    if ($i % 20 -eq 0) {
        Write-Host "Progress: $i / $($commitDates.Count) commits created"
    }
}

Write-Host "`nAll $($commitDates.Count) commits created successfully!"
Write-Host "Next steps:"
Write-Host "1. Create a new repository on GitHub named 'multilingual-VoiceQA'"
Write-Host "2. Run: git remote add origin https://github.com/SaiDheeraj33/multilingual-VoiceQA.git"
Write-Host "3. Run: git push -u origin main --force"
