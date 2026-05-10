param(
    [string]$Config = (Join-Path $PSScriptRoot '../configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py'),
    [int]$Gpus = 1,
    [string]$WorkDir = (Join-Path $PSScriptRoot '../work_dirs/atss_r50_fpn_1x_anti_uav_thermal'),
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ExtraArgs
)

$ErrorActionPreference = 'Stop'

$Config = (Resolve-Path $Config).Path
$WorkDir = [System.IO.Path]::GetFullPath($WorkDir)
$TrainScript = (Resolve-Path (Join-Path $PSScriptRoot 'train.py')).Path

if ($Gpus -gt 1) {
    python -m torch.distributed.run --standalone --nproc_per_node $Gpus $TrainScript $Config --launcher pytorch --work-dir $WorkDir @ExtraArgs
} else {
    python $TrainScript $Config --work-dir $WorkDir @ExtraArgs
}