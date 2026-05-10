#!/usr/bin/env bash

set -e

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
CONFIG=${1:-"$SCRIPT_DIR/../configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py"}
GPUS=${2:-1}
WORK_DIR=${WORK_DIR:-"$SCRIPT_DIR/../work_dirs/atss_r50_fpn_1x_anti_uav_thermal"}
EXTRA_ARGS=("${@:3}")

bash "$SCRIPT_DIR/dist_train.sh" "$CONFIG" "$GPUS" --work-dir "$WORK_DIR" "${EXTRA_ARGS[@]}"