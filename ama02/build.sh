#!/bin/bash
# build.sh <project_dir> [--audio]
export PRJ=$(realpath "$1"); D=$(dirname "$(realpath "$0")"); python3 $D/../_kit/ads.py "$PRJ" $2 && python3 $D/footage.py "$PRJ"
