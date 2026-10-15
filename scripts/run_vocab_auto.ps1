# Run until all curriculum vocabulary assets exist. Requires OPENAI_API_KEY for scene images.
# Configure: copy scripts/vocab_auto.env.example -> scripts/vocab_auto.env

$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not $env:HTTPS_PROXY -and -not $env:HTTP_PROXY) {
  $env:HTTPS_PROXY = "socks5://127.0.0.1:7891"
}

python scripts/vocab_auto_generate.py @args
