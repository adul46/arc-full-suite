import os
import time
import requests
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)

RPC_URL      = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")
TG_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TG_CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID", "")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL_SEC", "60"))

def log(msg, color=Fore.WHITE):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{color}[{timestamp}] {msg}{Style.RESET_ALL}")

def send_telegram(msg):
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        return
    try:
        url = f"https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage"
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": msg}, timeout=10)
    except:
        pass

def check_node():
    try:
        payload = {"jsonrpc": "2.0", "method": "eth_blockNumber", "params": [], "id": 1}
        response = requests.post(RPC_URL, json=payload, timeout=10)
        result = response.json()
        if result and "result" in result:
            block = int(result["result"], 16)
            log(f"Node OK — Latest Block: #{block}", Fore.GREEN)
            return True
    except Exception as e:
        log(f"Node DOWN — {e}", Fore.RED)
        send_telegram(f"Arc Node ALERT!\nNode is DOWN!\nError: {e}")
        return False

def main():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║           ARC NODE MONITOR                       ║
╚══════════════════════════════════════════════════╝
""")
    log(f"Monitoring every {CHECK_INTERVAL} seconds...", Fore.YELLOW)
    send_telegram("Arc Node Monitor started!")

    while True:
        check_node()
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
