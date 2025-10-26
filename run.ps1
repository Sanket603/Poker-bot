# PowerShell script to run Python scripts with the correct interpreter
# Usage: .\run.ps1 modules/test_screen_capture.py

$PYTHON_PATH = "C:\Users\namra\AppData\Local\Programs\Python\Python313\python.exe"

if ($args.Count -eq 0) {
    Write-Host "Usage: .\run.ps1 <script.py> [arguments...]"
    Write-Host "Example: .\run.ps1 modules/test_screen_capture.py"
    exit 1
}

& $PYTHON_PATH $args
