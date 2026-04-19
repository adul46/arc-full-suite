#!/bin/bash

echo "======================================"
echo "     ARC BOT RESTART SCRIPT          "
echo "======================================"

# Kill existing screen session
echo "[1/2] Stopping existing bot..."
screen -S arc-bot -X quit 2>/dev/null
echo "Stopped!"

# Start new session
echo "[2/2] Starting bot..."
screen -S arc-bot -dm python3 ../bot/bot.py
echo "Bot started in background!"

echo ""
echo "======================================"
echo "To view logs run:"
echo "  screen -r arc-bot"
echo "======================================"
