#!/bin/bash

# Load environment variables from .env file if it exists
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Check if required environment variables are set
if [ -z "$VERTEX_PROJECT_ID" ]; then
    echo "Error: VERTEX_PROJECT_ID environment variable is not set"
    echo "Please create a .env file with the required variables (see .env.example)"
    exit 1
fi

# Run uvicorn with hot-reload for development
uvicorn main:app --host 0.0.0.0 --port 8080 --reload

