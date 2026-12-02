# ElectreeFi Device Node - one-click Windows setup
# Downloaded and run by the "setup file" (.bat) from Cockpit > Device Lab.
# Installs what is missing (Python, Node.js + Appium, adb), downloads the agent code
# from the Cockpit, writes the config and starts the node. Safe to run again.
# Compatible with Windows PowerShell 5.1. ASCII only.
param(
    [Parameter(Mandatory = $true)][string]$Cockpit,
    [Parameter(Mandatory = $true)][string]$Token,
    [string]$Name = $env:COMPUTERNAME,
    [string]$Root = (Join-Path $env:USERPROFILE 'ElectreeFi-DeviceNode'),
    [switch]$NoStart    # testing: do not copy to Desktop or start the node
)

$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'
$Cockpit = $Cockpit.TrimEnd('/')
New-Item -ItemType Directory -Force -Path $Root | Out-Null

function Step($n, $t) { Write-Host ''; Write-Host "[$n/7] $t" -ForegroundColor Cyan }
function Ok($t) { Write-Host "      OK   $t" -ForegroundColor Green }
function Warn($t) { Write-Host "      NOTE $t" -ForegroundColor Yellow }
function Fail($t) {
    Write-Host ''; Write-Host "      FAILED: $t" -ForegroundColor Red
    Write-Host '      Fix the item above and run the setup file again.' -ForegroundColor Red
    exit 1
}
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User') + ';' + (Join-Path $env:APPDATA 'npm')
}
function Have($cmd) { return [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Run-Native($exe, $argList) {
    # Runs a native command without PowerShell turning stderr into exceptions.
    $old = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    $out = & $exe @argList 2>&1 | Out-String
    $code = $LASTEXITCODE
    $ErrorActionPreference = $old
    return @{ Code = $code; Out = $out }
}
function Unzip($zipPath, $dest) {
    # Plain .NET extraction (Expand-Archive breaks when PowerShell 7 module paths leak into 5.1)
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    $destFull = [IO.Path]::GetFullPath($dest)
    $archive = [IO.Compression.ZipFile]::OpenRead($zipPath)
    try {
        foreach ($entry in $archive.Entries) {
            $target = [IO.Path]::GetFullPath((Join-Path $destFull $entry.FullName))
            if (-not $target.StartsWith($destFull, [StringComparison]::OrdinalIgnoreCase)) { continue }
            if ($entry.FullName.EndsWith('/')) { New-Item -ItemType Directory -Force -Path $target | Out-Null; continue }
            New-Item -ItemType Directory -Force -Path (Split-Path $target -Parent) | Out-Null
            [IO.Compression.ZipFileExtensions]::ExtractToFile($entry, $target, $true)
        }
    } finally { $archive.Dispose() }
}
function Winget-Install($id, $label) {
    if (-not (Have 'winget')) { Fail "$label is not installed and winget is not available. Install $label manually, then run this again." }
    Write-Host "      Installing $label (a Windows prompt may appear)..."
    $r = Run-Native 'winget' @('install', '-e', '--id', $id, '--silent', '--accept-source-agreements', '--accept-package-agreements')
    Refresh-Path
}

Write-Host '=====================================================' -ForegroundColor Cyan
Write-Host "  ElectreeFi Device Node setup  ($Name)" -ForegroundColor Cyan
Write-Host "  Cockpit: $Cockpit" -ForegroundColor Cyan
Write-Host "  Folder : $Root" -ForegroundColor Cyan
Write-Host '=====================================================' -ForegroundColor Cyan

# 1. Python ---------------------------------------------------------------------
Step 1 'Python 3.9+'
function Test-Python($exe, $prefixArgs) {
    if (-not (Have $exe)) { return $null }
    $probe = 'import sys;print(sys.executable);print(sys.version_info[0]*100+sys.version_info[1])'
    $r = Run-Native $exe ($prefixArgs + @('-c', $probe))
    $lines = @($r.Out.Trim() -split "`r?`n")
    # The Microsoft Store "python" alias prints nothing / fails; reject it.
    if ($r.Code -eq 0 -and $lines.Count -ge 2 -and (Test-Path $lines[0]) -and ([int]$lines[1]) -ge 309) { return $lines[0] }
    return $null
}
function Find-Python {
    $found = Test-Python 'py' @('-3')
    if (-not $found) { $found = Test-Python 'python' @() }
    return $found
}
$Py = Find-Python
if (-not $Py) { Winget-Install 'Python.Python.3.12' 'Python 3.12'; $Py = Find-Python }
if (-not $Py) { Fail 'Python 3.9+ not found. Install it from python.org (tick "Add to PATH").' }
Ok $Py

# 2. Node.js + Appium -------------------------------------------------------------
Step 2 'Node.js and Appium'
Refresh-Path
if (-not (Have 'node')) { Winget-Install 'OpenJS.NodeJS.LTS' 'Node.js LTS' }
if (-not (Have 'node')) { Fail 'Node.js not found. Install the LTS version from nodejs.org.' }
Ok ('Node.js ' + (Run-Native 'node' @('--version')).Out.Trim())
if (-not (Have 'appium')) {
    Write-Host '      Installing Appium (npm i -g appium)...'
    $r = Run-Native 'npm.cmd' @('install', '-g', 'appium')
    Refresh-Path
}
if (-not (Have 'appium')) { Fail 'Appium did not install. Run "npm install -g appium" in a new window to see the error.' }
Ok ('Appium ' + (Run-Native 'appium.cmd' @('--version')).Out.Trim())
$drivers = (Run-Native 'appium.cmd' @('driver', 'list', '--installed')).Out
if ($drivers -notmatch 'uiautomator2') {
    Write-Host '      Installing Android driver (uiautomator2)...'
    $r = Run-Native 'appium.cmd' @('driver', 'install', 'uiautomator2')
}
Ok 'Android driver uiautomator2'

# 3. adb (Android platform-tools) -------------------------------------------------
Step 3 'Android adb'
$Adb = $null
if (Have 'adb') { $Adb = (Get-Command adb).Source }
if (-not $Adb) {
    $sdk = Join-Path $Root 'android-sdk'
    $Adb = Join-Path $sdk 'platform-tools\adb.exe'
    if (-not (Test-Path $Adb)) {
        Write-Host '      Downloading Google platform-tools...'
        $zip = Join-Path $env:TEMP 'platform-tools.zip'
        Invoke-WebRequest -UseBasicParsing 'https://dl.google.com/android/repository/platform-tools-latest-windows.zip' -OutFile $zip
        Unzip $zip $sdk
        Remove-Item $zip -Force
    }
}
if (-not (Test-Path $Adb)) { Fail 'adb could not be installed.' }
$AndroidHome = Split-Path (Split-Path $Adb -Parent) -Parent
if ($env:ANDROID_HOME -and (Test-Path (Join-Path $env:ANDROID_HOME 'platform-tools\adb.exe'))) {
    $AndroidHome = $env:ANDROID_HOME
    $Adb = Join-Path $AndroidHome 'platform-tools\adb.exe'
} elseif (-not $env:ANDROID_HOME -or -not (Test-Path $env:ANDROID_HOME)) {
    [Environment]::SetEnvironmentVariable('ANDROID_HOME', $AndroidHome, 'User')
    $env:ANDROID_HOME = $AndroidHome
}
Ok $Adb
if (-not (Have 'java')) { Warn 'Java is not installed. Most runs work without it; if Appium asks for JAVA_HOME, install "Microsoft OpenJDK 17".' }

# 4. Agent code from the Cockpit ----------------------------------------------------
Step 4 'Downloading agent and test code from the Cockpit'
$zip = Join-Path $env:TEMP 'electreefi-device-agent.zip'
try {
    Invoke-WebRequest -UseBasicParsing "$Cockpit/api/agent/bundle.zip" -Headers @{ 'X-Agent-Token' = $Token } -OutFile $zip
} catch {
    Fail "Could not download from $Cockpit ($($_.Exception.Message)). Is the token correct? Create a new token in Device Lab."
}
$AppDir = Join-Path $Root 'Appium'
New-Item -ItemType Directory -Force -Path $AppDir | Out-Null
Unzip $zip $AppDir
Remove-Item $zip -Force
Ok $AppDir

# 5. Python packages ---------------------------------------------------------------
Step 5 'Python packages (first time takes a few minutes)'
$Venv = Join-Path $Root 'venv'
$VPy = Join-Path $Venv 'Scripts\python.exe'
if (-not (Test-Path $VPy)) { $r = Run-Native $Py @('-m', 'venv', $Venv) }
if (-not (Test-Path $VPy)) { Fail 'Could not create the Python virtual environment.' }
$r = Run-Native $VPy @('-m', 'pip', 'install', '--quiet', '--upgrade', 'pip')
$r = Run-Native $VPy @('-m', 'pip', 'install', '--quiet', '-r', (Join-Path $AppDir 'requirements.txt'))
if ($r.Code -ne 0) { Write-Host $r.Out; Fail 'pip install failed (see above).' }
Ok 'Requirements installed'

# 6. Configuration + start file -----------------------------------------------------
Step 6 'Writing configuration'
$envFile = Join-Path $AppDir 'device_agent\.env'
$managed = @('COCKPIT_URL', 'AGENT_TOKEN', 'NODE_NAME', 'APPIUM_SERVER_URL', 'ADB_PATH', 'GO_IOS_PATH', 'PYTHON_BIN', 'VERIFY_TLS')
$keep = @()
if (Test-Path $envFile) {
    # keep settings the user added by hand (e.g. DEVICE_UNLOCK_PIN, KEEP_PC_AWAKE, GO_IOS_PATH)
    foreach ($line in (Get-Content $envFile)) {
        $k = ($line -split '=', 2)[0].Trim()
        if ($k -eq 'GO_IOS_PATH' -and ($line -split '=', 2)[1]) { $keep += $line; continue }
        if ($k -and -not $k.StartsWith('#') -and ($managed -notcontains $k)) { $keep += $line }
    }
}
$lines = @(
    "COCKPIT_URL=$Cockpit",
    "AGENT_TOKEN=$Token",
    "NODE_NAME=$Name",
    'APPIUM_SERVER_URL=http://127.0.0.1:4723',
    "ADB_PATH=$Adb",
    "PYTHON_BIN=$VPy",
    'VERIFY_TLS=1'
)
if (-not ($keep | Where-Object { $_ -like 'GO_IOS_PATH=*' })) { $lines += 'GO_IOS_PATH=' }
($lines + $keep) | Set-Content -Encoding ASCII $envFile
if ($keep.Count) { Ok ("Kept your settings: " + (($keep | ForEach-Object { ($_ -split '=', 2)[0] }) -join ', ')) }

$startBat = Join-Path $Root 'Start-ElectreeFi-Device-Node.bat'
@(
    '@echo off',
    'title ElectreeFi Device Node',
    "set `"ANDROID_HOME=$AndroidHome`"",
    "set `"PATH=$AndroidHome\platform-tools;%APPDATA%\npm;%PATH%`"",
    'echo Starting Appium server (minimised window)...',
    'start "Appium Server" /min cmd /c appium --address 127.0.0.1 --port 4723 --relaxed-security',
    'timeout /t 6 /nobreak >nul',
    'echo Starting ElectreeFi Device Agent. Keep this window open while tests run.',
    'set "AGENT_RESTART_LOOP=1"',
    ':agentloop',
    "`"$VPy`" `"$AppDir\device_agent\agent.py`"",
    'if %errorlevel%==3 (echo Agent updated, restarting... & goto agentloop)',
    'pause'
) | Set-Content -Encoding ASCII $startBat
if ($NoStart) {
    Ok "Start file: $startBat (test mode: not copied to Desktop, not started)"
    exit 0
}
$desktop = [Environment]::GetFolderPath('Desktop')
Copy-Item $startBat (Join-Path $desktop 'Start-ElectreeFi-Device-Node.bat') -Force
Ok "Start file on your Desktop: Start-ElectreeFi-Device-Node.bat"

# 7. Start ---------------------------------------------------------------------------
Step 7 'Starting the device node'
Start-Process -FilePath $startBat -WorkingDirectory $Root
Write-Host ''
Write-Host '=====================================================' -ForegroundColor Green
Write-Host '  Done. The node turns ONLINE in Device Lab within ~15 s.' -ForegroundColor Green
Write-Host '  Now plug in the Android phone (USB debugging ON) and' -ForegroundColor Green
Write-Host '  tap "Allow" on the phone. It appears under Connected Devices.' -ForegroundColor Green
Write-Host '  Next time: double-click Start-ElectreeFi-Device-Node.bat' -ForegroundColor Green
Write-Host '  on your Desktop.' -ForegroundColor Green
Write-Host '=====================================================' -ForegroundColor Green
