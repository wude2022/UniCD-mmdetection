#!/usr/bin/env bash
set -e

CONFIG=${1:-configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py}
WORK_DIR=${2:-work_dirs/atss_r50_fpn_1x_anti_uav_thermal}

PYTHONPATH="$(dirname "$0")/..":$PYTHONPATH \
python "$(dirname "$0")/train.py" "$CONFIG" --work-dir "$WORK_DIR" ${@:3}
