# PowerShell startup script for FlashBomb
Write-Host "Starting FlashBomb server..." -ForegroundColor Green
Write-Host ""

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Verify activation
if ($env:VIRTUAL_ENV) {
    Write-Host "✓ Virtual environment activated: $env:VIRTUAL_ENV" -ForegroundColor Green
} else {
    Write-Host "✗ ERROR: Failed to activate virtual environment!" -ForegroundColor Red
    Write-Host "Please run: .\venv\Scripts\Activate.ps1" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Clear Python cache
Write-Host "Clearing Python cache..." -ForegroundColor Yellow
if (Test-Path "app\__pycache__") { Remove-Item -Path "app\__pycache__" -Recurse -Force }
if (Test-Path "app\services\__pycache__") { Remove-Item -Path "app\services\__pycache__" -Recurse -Force }
Write-Host "✓ Cache cleared." -ForegroundColor Green
Write-Host ""

# Start the server
Write-Host "Starting Flask server..." -ForegroundColor Green
Write-Host "=" * 50
Write-Host ""

python app.py
