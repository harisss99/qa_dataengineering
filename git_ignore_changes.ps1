# PowerShell script to ignore changes to specific files in Git

Write-Host "Running Git commands to ignore changes to specific files..." -ForegroundColor Green

# Ignore changes to config_variables.yml
git update-index --assume-unchanged config_variables.yml
Write-Host "Configured Git to ignore changes to config_variables.yml" -ForegroundColor Cyan

# Ignore changes to all HTML files in the reports directory
Get-ChildItem -Path "reports" -Filter "*.html" | ForEach-Object {
    git update-index --assume-unchanged $_.FullName
    Write-Host "Configured Git to ignore changes to $($_.Name)" -ForegroundColor Cyan
}

Write-Host "`nDone! Changes to config_variables.yml and report files will no longer be tracked." -ForegroundColor Green
Write-Host "`nNote: If you add new report files, you may need to run this script again." -ForegroundColor Yellow

Write-Host "`nTo start tracking changes again, use:" -ForegroundColor Magenta
Write-Host "git update-index --no-assume-unchanged config_variables.yml" -ForegroundColor White
Write-Host "git update-index --no-assume-unchanged reports\*.html" -ForegroundColor White