#!/bin/bash

echo "======================================"
echo "     ARC NODE DEPLOY SCRIPT          "
echo "======================================"

# Update system
echo "[1/4] Updating system..."
sudo apt update && sudo apt upgrade -y

# Install dependencies
echo "[2/4] Installing dependencies..."
sudo apt install -y python3 python3-pip git curl screen

# Install Python packages
echo "[3/4] Installing Python packages..."
pip install -r ../bot/requirements.txt

# Setup .env
echo "[4/4] Setting up environment..."
if [ ! -f ../.env ]; then
    cp ../.env.example ../.env
    echo "Created .env file — please fill in your private keys!"
else
    echo ".env already exists — skipping"
fi

echo ""
echo "======================================"
echo "Deploy complete! Run with:"
echo "  screen -S arc-bot python3 ../bot/bot.py"
echo "======================================"
