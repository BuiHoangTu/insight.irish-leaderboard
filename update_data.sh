#!/bin/bash

set -euo pipefail

CONTAINER_NAME="irish_leaderboard"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOCAL_DATA_PATH="$SCRIPT_DIR/leaderboard/data/data.csv"
CONTAINER_DATA_PATH="/app/leaderboard/data/data.csv"
RESTART_CONTAINER=false

usage() {
  echo "Usage: $0 [--restart]"
  echo
  echo "Copies $LOCAL_DATA_PATH into the running Docker container."
  echo "Use --restart to restart the container immediately after copying."
}

for arg in "$@"; do
  case "$arg" in
    --restart)
      RESTART_CONTAINER=true
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $arg"
      usage
      exit 1
      ;;
  esac
done

if [ ! -f "$LOCAL_DATA_PATH" ]; then
  echo "Missing local data file: $LOCAL_DATA_PATH"
  exit 1
fi

if ! sudo docker container inspect "$CONTAINER_NAME" >/dev/null 2>&1; then
  echo "Container does not exist: $CONTAINER_NAME"
  echo "Run ./deploy.sh first, then try again."
  exit 1
fi

if [ "$(sudo docker inspect -f '{{.State.Running}}' "$CONTAINER_NAME")" != "true" ]; then
  echo "Container is not running: $CONTAINER_NAME"
  echo "Start it with: sudo docker start $CONTAINER_NAME"
  exit 1
fi

echo "Copying $LOCAL_DATA_PATH to $CONTAINER_NAME:$CONTAINER_DATA_PATH..."
sudo docker cp "$LOCAL_DATA_PATH" "$CONTAINER_NAME:$CONTAINER_DATA_PATH"

if [ "$RESTART_CONTAINER" = true ]; then
  echo "Restarting $CONTAINER_NAME..."
  sudo docker restart "$CONTAINER_NAME" >/dev/null
  echo "Data update complete. Container restarted."
else
  echo "Data update complete."
  echo "The app refreshes cached data within 60 seconds. Use --restart for an immediate refresh."
fi
