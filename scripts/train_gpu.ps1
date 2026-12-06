# Stage 7 training run for a PC with an NVIDIA GPU (decision 029).
#
#   powershell -ExecutionPolicy Bypass -File scripts\train_gpu.ps1
#
# Options:
#   -Cuda cu128      PyTorch CUDA build. Use cu128 for RTX 50-series cards; cu126 suits most others.
#   -Epochs 4        Training epochs (the best epoch on the dev split is kept).
#   -BatchSize 32    Lower it (e.g. 16) if the GPU runs out of memory.
#   -AllowCpu        Train on the CPU if CUDA is unavailable instead of stopping.
#
# What it does: creates backend\.venv-train, installs CUDA PyTorch and the
# training extra, checks the GPU, downloads the base MiniLM model (explicit,
# ~90 MB), checks the frozen test-split lock, runs the backend tests, trains,
# and prints the release zip, its sha256 and the command to publish it.
# Nothing is uploaded automatically.

param(
    [string]$Cuda = "cu126",
    [int]$Epochs = 4,
    [int]$BatchSize = 32,
    [switch]$AllowCpu
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

function Invoke-Step {
    param([string]$Name, [scriptblock]$Command)
    Write-Host ""
    Write-Host "==> $Name" -ForegroundColor Cyan
    & $Command
    if ($LASTEXITCODE -ne 0) {
        Write-Host "FAILED: $Name (exit code $LASTEXITCODE)" -ForegroundColor Red
        exit $LASTEXITCODE
    }
}

$venv = Join-Path $root "backend\.venv-train"
$py = Join-Path $venv "Scripts\python.exe"

if (-not (Test-Path $py)) {
    Invoke-Step "Create training environment" { python -m venv $venv }
}
Invoke-Step "Upgrade pip" { & $py -m pip install --upgrade pip }
Invoke-Step "Install PyTorch ($Cuda)" { & $py -m pip install torch --index-url "https://download.pytorch.org/whl/$Cuda" }
Invoke-Step "Install AlgoLens with training extras" { & $py -m pip install -e "backend[train,dev]" }

Write-Host ""
Write-Host "==> Check GPU" -ForegroundColor Cyan
& $py -c "import sys, torch; ok = torch.cuda.is_available(); print('CUDA available:', ok); print('GPU:', torch.cuda.get_device_name(0) if ok else 'none'); sys.exit(0 if ok else 3)"
if ($LASTEXITCODE -ne 0) {
    if ($AllowCpu) {
        Write-Host "CUDA not available; continuing on the CPU because -AllowCpu was given." -ForegroundColor Yellow
    } else {
        Write-Host "CUDA is not available. Update the NVIDIA driver, or try -Cuda cu128 (RTX 50-series) or -Cuda cu124. Use -AllowCpu to train on the CPU." -ForegroundColor Red
        exit 3
    }
}

$baseMarker = Join-Path $root ".cache\models\all-MiniLM-L6-v2\algolens_model.json"
if (-not (Test-Path $baseMarker)) {
    Invoke-Step "Download base MiniLM model (~90 MB, explicit)" { & $py -m app.retrieval.setup_model --download }
}
Invoke-Step "Check frozen test-split lock" { & $py -m app.training.lock }

Push-Location (Join-Path $root "backend")
try {
    Invoke-Step "Run backend tests" { & $py -m pytest -q }
} finally {
    Pop-Location
}

Invoke-Step "Train (dev split selects the best epoch)" { & $py -m app.training.train_embedder --epochs $Epochs --batch-size $BatchSize --seed 42 }

Write-Host ""
Write-Host "Done. Publish the zip with the gh command printed above, then share the release link." -ForegroundColor Green
