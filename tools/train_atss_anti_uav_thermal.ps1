param(
    [string]$Config = "configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py",
    [string]$WorkDir = "work_dirs/atss_r50_fpn_1x_anti_uav_thermal",
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ExtraArgs
)

$repoRoot = Split-Path -Parent $PSScriptRoot
if ($env:PYTHONPATH) {
    $env:PYTHONPATH = "$repoRoot;$env:PYTHONPATH"
} else {
    $env:PYTHONPATH = $repoRoot
}

python "$PSScriptRoot/train.py" $Config --work-dir $WorkDir @ExtraArgs
