#!/bin/bash

IMAGE_NAME="irish-llm-leaderboard:final"
CONTAINER_NAME="irish_leaderboard"

echo "Building Docker image..."
sudo docker build -t $IMAGE_NAME .

echo "Stopping existing container..."
sudo docker stop $CONTAINER_NAME 2>/dev/null || true

echo "Removing existing container..."
sudo docker rm $CONTAINER_NAME 2>/dev/null || true

echo "Starting new container..."
sudo docker run -d \
  --name $CONTAINER_NAME \
  -p 7860:7860 \
  $IMAGE_NAME

echo "Deployment complete."
