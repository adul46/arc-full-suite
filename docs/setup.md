# Setup Guide

## Requirements
- Python 3.8+
- VPS or local machine
- Arc Testnet wallet

## Installation

### 1. Clone the repo
```bash
git clone https://github.com/issam2021/arc-full-suite.git
cd arc-full-suite
```

### 2. Install dependencies
```bash
pip install -r bot/requirements.txt
```

### 3. Setup environment
```bash
cp .env.example .env
nano .env
```

### 4. Run the bot
```bash
python3 bot/bot.py
```

### 5. Run in background
```bash
screen -S arc-bot -dm python3 bot/bot.py
screen -r arc-bot
```

## Toolkit

### Check wallets
```bash
python3 toolkit/wallet_checker.py
```

### Track transactions
```bash
python3 toolkit/tx_tracker.py
```

### Claim faucet
```bash
python3 toolkit/faucet_claimer.py
```

## Node Manager

### Deploy
```bash
bash node-manager/deploy.sh
```

### Restart bot
```bash
bash node-manager/restart.sh
```

### Monitor node
```bash
python3 node-manager/monitor.py
```
