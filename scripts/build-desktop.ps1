#requires -Version 5.1
<#
.SYNOPSIS
  Builds the kids-english desktop app for Windows (frontend + backend + exe).

.DESCRIPTION
  Steps:
    1. frontend  : npm install (if needed) + vite build
    2. backend   : mvn package (fat jar with frontend dist baked in)
    3. runtime   : jlink a trimmed Java 21 runtime (Swing needed for the
                   first-run data-dir picker)
    4. package   : jpackage app-image at build/desktop/kids-english/
                   (kids-english.exe + runtime; zip that folder to distribute)

  On first launch the exe asks where to store learning data (default
  ~/kids-english) and remembers the choice in ~/kids-english/app.properties.

.PARAMETER JdkHome
  Path to a JDK 21+ home. Auto-detected when omitted.

.PARAMETER SkipTests
  Skip backend tests.

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File scripts/build-desktop.ps1
#>
[CmdletBinding()]
param(
  [string]$JdkHome,
  [switch]$SkipTests
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot

function Find-Jdk21([string]$Hint) {
  $candidates = @()
  if ($Hint) { $candidates += $Hint }
  if ($env:JAVA_HOME) { $candidates += $env:JAVA_HOME }
  $candidates += Get-ChildItem 'C:\Program Files\Java' -Directory -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match 'jdk' } | ForEach-Object { $_.FullName }
  foreach ($c in $candidates) {
    $java = Join-Path $c 'bin\java.exe'
    if (-not (Test-Path $java)) { continue }
    # java -version writes to stderr; go through cmd so PS5.1 does not turn it
    # into a terminating error under $ErrorActionPreference='Stop'.
    $v = cmd /c "`"$java`" -version 2`>&1" | Select-Object -First 1
    if ("$v" -match '"(\d+)' -and [int]$Matches[1] -ge 21) { return $c }
  }
  throw 'JDK 21+ not found. Pass -JdkHome <path-to-jdk21>.'
}

$jdk = Find-Jdk21 $JdkHome
$env:JAVA_HOME = $jdk
$env:Path = "$jdk\bin;$env:Path"
Write-Host ">> JDK: $jdk"

# --- 1. frontend ------------------------------------------------------------
Write-Host '>> Building frontend...'
Push-Location (Join-Path $root 'frontend')
try {
  if (-not (Test-Path 'node_modules')) { npm install --no-audit --no-fund }
  npm run build
  if ($LASTEXITCODE) { throw "frontend build failed ($LASTEXITCODE)" }
} finally { Pop-Location }

# --- 2. backend -------------------------------------------------------------
Write-Host '>> Packaging backend jar...'
Push-Location (Join-Path $root 'backend')
try {
  $mvnArgs = @('package')
  if ($SkipTests) { $mvnArgs += '-DskipTests' }
  & mvn @mvnArgs
  if ($LASTEXITCODE) { throw "mvn package failed ($LASTEXITCODE)" }
} finally { Pop-Location }

$pom = Get-Content (Join-Path $root 'backend\pom.xml') -Raw
$version = [regex]::Match($pom, 'kids-3d-english</artifactId><version>([^<]+)</version>').Groups[1].Value
if (-not $version) { throw 'Cannot read project version from backend/pom.xml' }
$jarName = "kids-3d-english-$version.jar"
$jar = Join-Path $root "backend\target\$jarName"
if (-not (Test-Path $jar)) { throw "Fat jar not found: $jar" }

# --- 3. staging + runtime ---------------------------------------------------
$buildDir = Join-Path $root 'build'
$staging = Join-Path $buildDir 'staging'
$runtime = Join-Path $buildDir 'runtime'
$dest = Join-Path $buildDir 'desktop'
foreach ($p in @($staging, $runtime, "$dest\kids-english")) {
  if (Test-Path $p) { Remove-Item -Recurse -Force $p }
}
New-Item -ItemType Directory -Force -Path $staging | Out-Null
Copy-Item $jar (Join-Path $staging $jarName)

Write-Host '>> Linking java runtime...'
$modules = 'java.base,java.compiler,java.desktop,java.instrument,java.management,java.management.rmi,java.naming,java.net.http,java.prefs,java.rmi,java.scripting,java.sql,java.sql.rowset,java.transaction.xa,java.xml,jdk.crypto.ec,jdk.unsupported,jdk.zipfs'
& jlink --add-modules $modules --strip-debug --no-man-pages --no-header-files --compress=2 --output $runtime
if ($LASTEXITCODE) { throw "jlink failed ($LASTEXITCODE)" }

# --- 4. jpackage ------------------------------------------------------------
Write-Host '>> Packaging exe (jpackage)...'
& jpackage --type app-image --name kids-english --app-version $version --vendor kids-english `
  --input $staging --main-jar $jarName `
  --runtime-image $runtime --dest $dest `
  --java-options '-Dfile.encoding=UTF-8' `
  --java-options '-Dkids.desktop.enabled=true' `
  --java-options '-Dkids.desktop.auto-open-browser=true'
if ($LASTEXITCODE) { throw "jpackage failed ($LASTEXITCODE)" }

$exe = Join-Path $dest 'kids-english\kids-english.exe'
Write-Host ''
Write-Host '== Done ======================================================='
Write-Host "App:  $dest\kids-english\"
Write-Host "Exe:  $exe"
Write-Host 'Zip the kids-english folder and send it; no Java install is needed.'
Write-Host 'First launch asks for a data folder; later launches reuse it.'
