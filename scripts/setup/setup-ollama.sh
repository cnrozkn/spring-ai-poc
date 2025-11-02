#!/bin/bash

# Ollama Model Setup Script
# This script pulls the LLaVA model into the Ollama container

echo "=================================="
echo "Fashion Outfit AI - Model Setup"
echo "=================================="
echo ""

# Check if docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if ollama container is running
if ! docker ps | grep -q "fashion-ai-ollama"; then
    echo "❌ Ollama container is not running."
    echo "Please start the services first with: docker-compose up -d"
    exit 1
fi

echo "✅ Docker is running"
echo "✅ Ollama container found"
echo ""

echo "📥 Pulling LLaVA model (this may take 5-15 minutes)..."
echo ""

docker exec -it fashion-ai-ollama ollama pull llava

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "✅ Setup completed successfully!"
    echo "=================================="
    echo ""
    echo "You can now use the API:"
    echo "http://localhost:8080/api/outfit/recommend"
    echo ""
    echo "Check if the API is healthy:"
    echo "curl http://localhost:8080/api/outfit/health"
else
    echo ""
    echo "❌ Failed to pull the model. Please check the logs:"
    echo "docker logs fashion-ai-ollama"
    exit 1
fi

