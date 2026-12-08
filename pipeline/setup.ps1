# Idempotent setup for Windows (Windows twin of pipeline/setup.sh): python deps + Kokoro voice model + DejaVu fonts.
#   powershell -ExecutionPolicy Bypass -File pipeline\setup.ps1
# Needs Python 3 and ffmpeg on PATH (winget install Python.Python.3.12 Gyan.FFmpeg).
# Blender (optional, 3D hero shots): winget install BlenderFoundation.Blender. It is NOT put on PATH; call it as
#   & (Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Filter blender.exe | Select-Object -Last 1).FullName -b -P pipeline/blender/space_shot.py -- ...
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
python -m pip install -q --disable-pip-version-check yt-dlp kokoro-onnx soundfile pillow matplotlib faster-whisper opencv-python-headless jiwer
New-Item -ItemType Directory -Force models | Out-Null
foreach ($f in 'kokoro-v1.0.onnx', 'voices-v1.0.bin') {
    if (-not ((Test-Path "models\$f") -and (Get-Item "models\$f").Length -gt 0)) {
        curl.exe -sSL --fail -o "models\$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
    }
}
# DejaVu fonts (free license, see assets/fonts/LICENSE-DejaVu.txt): Linux has them in /usr/share/fonts, Windows does not.
if (-not (Test-Path 'assets\fonts\DejaVuSans-Bold.ttf')) {
    $tmp = Join-Path $env:TEMP ('dejavu_' + [guid]::NewGuid())
    New-Item -ItemType Directory -Force $tmp, 'assets\fonts' | Out-Null
    curl.exe -sSL --fail -o "$tmp\dejavu.zip" 'https://github.com/dejavu-fonts/dejavu-fonts/releases/download/version_2_37/dejavu-fonts-ttf-2.37.zip'
    Expand-Archive -Force "$tmp\dejavu.zip" "$tmp\x"
    Copy-Item "$tmp\x\dejavu-fonts-ttf-2.37\ttf\*.ttf" 'assets\fonts\'
    Copy-Item "$tmp\x\dejavu-fonts-ttf-2.37\LICENSE" 'assets\fonts\LICENSE-DejaVu.txt'
    Remove-Item -Recurse -Force $tmp
}
foreach ($c in 'ffmpeg', 'ffprobe', 'curl.exe') { if (-not (Get-Command $c -ErrorAction SilentlyContinue)) { Write-Warning "$c not on PATH" } }
$bl = Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Filter blender.exe -ErrorAction SilentlyContinue | Select-Object -Last 1
if ($bl) { "blender: $($bl.FullName)" } else { Write-Warning 'Blender not installed (optional)' }
'setup ok'
