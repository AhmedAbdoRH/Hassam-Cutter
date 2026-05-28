# Video Silence Remover - PowerShell Startup Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    Video Silence Remover - تشغيل التطبيق" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# التحقق من وجود الملفات
$requiredFiles = @(
    "app\main.py",
    "templates\index.html",
    "silence_remover.py",
    "requirements.txt"
)

$missingFiles = @()
foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Host "❌ ملفات مفقودة:" -ForegroundColor Red
    foreach ($file in $missingFiles) {
        Write-Host "   - $file" -ForegroundColor Red
    }
    Write-Host ""
    Write-Host "تأكد من أنك في المجلد الصحيح للمشروع." -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ جميع الملفات المطلوبة موجودة" -ForegroundColor Green
Write-Host ""

# البحث عن Python
$pythonPaths = @(
    ".\venv\Scripts\python.exe",
    "python",
    "python3",
    "py"
)

$pythonExe = $null
foreach ($path in $pythonPaths) {
    try {
        if ($path -like ".\*") {
            if (Test-Path $path) {
                $pythonExe = $path
                break
            }
        } else {
            $result = Get-Command $path -ErrorAction SilentlyContinue
            if ($result) {
                $pythonExe = $path
                break
            }
        }
    }
    catch {
        continue
    }
}

if (-not $pythonExe) {
    Write-Host "❌ لم يتم العثور على Python" -ForegroundColor Red
    Write-Host ""
    Write-Host "🔧 حلول مقترحة:" -ForegroundColor Yellow
    Write-Host "   1. تثبيت Python من python.org" -ForegroundColor Yellow
    Write-Host "   2. أو تثبيت من Microsoft Store" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ تم العثور على Python: $pythonExe" -ForegroundColor Green
Write-Host ""

# محاولة تشغيل التطبيق
try {
    Write-Host "🚀 تشغيل التطبيق..." -ForegroundColor Green
    Write-Host "📱 سيكون متاحاً على: http://localhost:8000" -ForegroundColor Cyan
    Write-Host "📚 الوثائق: http://localhost:8000/docs" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "⏹️  لإيقاف التطبيق: اضغط Ctrl+C" -ForegroundColor Yellow
    Write-Host ""
    
    # تشغيل uvicorn
    & $pythonExe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
}
catch {
    Write-Host "❌ خطأ في تشغيل التطبيق: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "🔧 حلول مقترحة:" -ForegroundColor Yellow
    Write-Host "   1. تأكد من تثبيت المتطلبات: pip install -r requirements.txt" -ForegroundColor Yellow
    Write-Host "   2. تأكد من وجود Python 3.8+" -ForegroundColor Yellow
    Write-Host "   3. تأكد من وجود ffmpeg في النظام" -ForegroundColor Yellow
}



