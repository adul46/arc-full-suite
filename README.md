⚡ Arc Full Suite

The most complete open-source toolkit for Arc Testnet — built for serious airdrop farmers.

Afficher l'image
Afficher l'image
Afficher l'image
Afficher l'image

🧩 What's Inside
ModuleDescription🤖 BotAuto-sends daily transactions to keep wallets active🛠️ ToolkitFaucet claimer, wallet checker, tx tracker📊 DashboardWeb UI to monitor all wallets in real-time🖥️ Node ManagerDeploy, monitor & auto-restart Arc nodes on VPS

✨ Features

🔑 Multi-wallet — manage unlimited wallets from one .env
🔄 Auto-retry — RPC failures handled automatically
📬 Telegram alerts — get notified on every TX or node event
📊 Live dashboard — monitor wallets, balances & TX history
🤖 Faucet auto-claim — never run out of testnet tokens
🖥️ Node manager — keep your Arc node running 24/7
📝 Full logging — every action saved to log files
⚙️ Fully configurable — everything controlled via .env


📁 Project Structure
arc-full-suite/
├── bot/                    # Daily activity bot
│   ├── bot.py
│   ├── requirements.txt
│   └── .env.example
├── toolkit/                # Helper tools
│   ├── faucet_claimer.py
│   ├── wallet_checker.py
│   └── tx_tracker.py
├── dashboard/              # Web UI
│   ├── index.html
│   ├── app.js
│   └── style.css
├── node-manager/           # VPS node management
│   ├── deploy.sh
│   ├── monitor.py
│   └── restart.sh
├── docs/                   # Documentation
│   ├── setup.md
│   └── usage.md
├── .env.example
├── .gitignore
└── README.md

⚙️ Quick Start
1. Clone the repo
bashgit clone https://github.com/issam2021/arc-full-suite.git
cd arc-full-suite
2. Setup environment
bashcp .env.example .env
nano .env  # fill in your private keys
3. Install dependencies
bashpip install -r bot/requirements.txt
4. Run the bot
bashpython bot/bot.py

🔐 Environment Variables
env# Wallets
PRIVATE_KEY=your_private_key_here
# PRIVATE_KEY_1=wallet_one
# PRIVATE_KEY_2=wallet_two

# Network
RPC_URL=https://rpc.testnet.arc.network
CHAIN_ID=5042002
EXPLORER_URL=https://testnet.arcscan.app

# Telegram (optional)
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# Settings
INTERVAL_HOURS=24
MAX_RETRIES=3
RETRY_DELAY_SEC=5

🌐 Arc Testnet Info
RPChttps://rpc.testnet.arc.networkChain ID5042002Explorerhttps://testnet.arcscan.appFaucethttps://faucet.circle.com

🗺️ Roadmap

 Multi-wallet bot with retry logic
 Telegram notifications
 Faucet auto-claimer
 Wallet checker & balance monitor
 TX tracker
 Web dashboard
 Node deploy & manager
 Docker support


🤝 Contributing
Contributions are welcome! Please read CONTRIBUTING.md first.

Fork the repo
Create a branch: git checkout -b feat/your-feature
Commit: git commit -m "feat: add something"
Push: git push origin feat/your-feature
Open a Pull Request


⚠️ Disclaimer
This project is for testnet use only. Never use your mainnet wallet private key. The authors are not responsible for any loss of funds.

📄 License
MIT License — free to use, modify and distribute.

<div align="center">
  <b>Built for the Arc Testnet community 🚀</b><br/>
  If this helped you, please give it a ⭐
</div>
