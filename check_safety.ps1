$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$rules = [ordered]@{
  "EG_PHONE" = "(\+?20|0)1[0125]\d{8}"
  "EMAIL" = "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
  "GOOGLE_API_KEY" = "AIza[0-9A-Za-z_-]{30,}"
  "OPENAI_STYLE_KEY" = "sk-[A-Za-z0-9]{20,}"
  "GITHUB_TOKEN" = "gh[pousr]_[A-Za-z0-9_]{20,}"
  "JWT" = "eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"
  "LOCAL_WINDOWS_PATH" = "[A-Za-z]:\\"
  "COMMON_SECRET_ASSIGNMENT" = '(?i)(api[_-]?key|token|secret|password|passwd|pwd)\s*[:=]\s*[''"]?[^''"\s]{8,}'
}

$files = Get-ChildItem -LiteralPath $root -Recurse -Force -File |
  Where-Object {
    $_.FullName -notmatch "\\\.git\\" -and
    $_.Name -notin @("check_safety.ps1") -and
    ($_.Extension -in @(".md", ".txt", ".json", ".yml", ".yaml") -or [string]::IsNullOrEmpty($_.Extension))
  }

$hits = @()
foreach ($file in $files) {
  $relative = $file.FullName.Substring($root.Length + 1)
  foreach ($rule in $rules.GetEnumerator()) {
    $found = Select-String -LiteralPath $file.FullName -Pattern $rule.Value -Encoding UTF8 -ErrorAction SilentlyContinue
    foreach ($match in $found) {
      $hits += [PSCustomObject]@{
        File = $relative
        Line = $match.LineNumber
        Rule = $rule.Key
      }
    }
  }
}

if ($hits.Count -gt 0) {
  Write-Host "SAFETY CHECK FAILED: possible public-memory leak(s) found." -ForegroundColor Red
  $hits | ForEach-Object { Write-Host ("{0}:{1}:{2}" -f $_.File, $_.Line, $_.Rule) }
  exit 1
}

Write-Host "SAFETY CHECK PASSED: no sensitive patterns found in public memory files." -ForegroundColor Green
exit 0
