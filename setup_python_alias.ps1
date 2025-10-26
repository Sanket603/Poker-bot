# Setup script to create a Python alias for Poker JARVIS
# This adds 'py313' as an alias to your PowerShell profile

$PYTHON_PATH = "C:\Users\namra\AppData\Local\Programs\Python\Python313\python.exe"

Write-Host "Setting up Python alias for Poker JARVIS..."
Write-Host "Python path: $PYTHON_PATH"

# Create alias for current session
Set-Alias -Name py313 -Value $PYTHON_PATH

Write-Host ""
Write-Host "✓ Alias 'py313' created for current session"
Write-Host ""
Write-Host "You can now use:"
Write-Host "  py313 modules/test_screen_capture.py"
Write-Host ""
Write-Host "Or use the run script:"
Write-Host "  .\run.ps1 modules/test_screen_capture.py"
Write-Host ""
Write-Host "To make the alias permanent, add this to your PowerShell profile:"
Write-Host "  Set-Alias -Name py313 -Value '$PYTHON_PATH'"
