# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
# On hosted Windows x64 only, separate fresh build I/O from measured deadlines.
# The workflow always runs the actual tests, even if counters are unavailable.
param([Parameter(Mandatory)][ValidateSet('source','packaged')][string]$Phase)
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_OS -ne 'Windows') {
  throw 'This probe requires a Windows Actions runner.'
}
New-Item -ItemType Directory -Force outputs/evidence | Out-Null
Get-Process -Name node,chrome,msedge,python,MsMpEng -ErrorAction SilentlyContinue |
  Group-Object ProcessName | Select-Object Name,Count
$counters = @('\Processor(_Total)\% Processor Time', '\PhysicalDisk(_Total)\Current Disk Queue Length', '\Memory\Available MBytes')
$counters += '\System\Processor Queue Length'
$elapsed = [Diagnostics.Stopwatch]::StartNew()
$samples = 0
$quiet = 0
$until = [DateTime]::UtcNow.AddSeconds(60)
while ($quiet -lt 3 -and [DateTime]::UtcNow -lt $until) {
  $sample = (Get-Counter -Counter $counters).CounterSamples.CookedValue
  $samples++
  Write-Host ('CPU {0:N1}% disk queue {1} free MiB {2} CPU queue {3}' -f $sample[0],$sample[1],$sample[2],$sample[3])
  $quiet = if ($sample[0] -lt 50 -and $sample[1] -lt 2) { $quiet + 1 } else { 0 }
}
$state = if ($quiet -ge 3) { 'quiet' } else { '60s cap reached' }
$line = "Windows $Phase preflight was $state after $samples samples ($($elapsed.ElapsedMilliseconds) ms)."
if ($quiet -lt 3) { Write-Host "::warning::$line" }
$line | Add-Content -Path $env:GITHUB_STEP_SUMMARY
Write-Host $line
$argsList = ($counters | ForEach-Object { '"' + $_ + '"' }) -join ' '
$monitor = Start-Process typeperf.exe -ArgumentList "$argsList -si 1 -sc 420 -o outputs\evidence\pi-$Phase-load.csv" -PassThru
$monitor.PriorityClass = 'BelowNormal'
