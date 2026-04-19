import os
import time
import schedule
import requests
import logging
from eth_account import Account
from dotenv import load_dotenv
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
load_dotenv()

RPC_URL      = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")
CHAIN_ID     = int(os.getenv("CHAIN_ID", "5042002"))
EXPLORER_URL = os.getenv("EXPLORER_URL", "https://testnet.arcscan.app")
TG_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TG_CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID", "")
INTERVAL_HRS = int(os.getenv("INTERVAL_HOURS", "24"))
MAX_RETRIES  = int(os.getenv("MAX_RETRIES", "3"))
RETRY_DELAY  = int(os.getenv("RETRY_DELAY_SEC", "5"))

logging.basicConfig(
    filename="bot_activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log(msg, color=Fore.WHITE):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{color}[{timestamp}] {msg}{Style.RESET_ALL}")
    logging.info(msg)

def show_banner():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║        ARC TESTNET ACTIVITY BOT v2.0             ║
║   Multi-Wallet · Retry Logic · Telegram Alerts   ║
╚══════════════════════════════════════════════════╝
""" + Style.RESET_ALL)

def send_telegram(msg: str):
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        return
    try:
        url = f"https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage"
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": msg}, timeout=10)
    except Exception as e:
        log(f"Telegram notification failed: {e}", Fore.YELLOW)

def rpc_call(method, params=[], retries=MAX_RETRIES):
    payload = {"jsonrpc": "2.0", "method": method, "params": params, "id": 1}
    for attempt in range(1, retries + 1):
        try:
            response = requests.post(RPC_URL, json=payload, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            log(f"RPC call failed (attempt {attempt}/{retries}): {e}", Fore.YELLOW)
            if attempt < retries:
                time.sleep(RETRY_DELAY)
    log(f"RPC call '{method}' failed after {retries} attempts.", Fore.RED)
    return None

def get_balance(address):
    result = rpc_call("eth_getBalance", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_nonce(address):
    result = rpc_call("eth_getTransactionCount", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_gas_price():
    result = rpc_call("eth_gasPrice")
    if result and "result" in result:
        return int(result["result"], 16)
    return 20_000_000_000

def send_transaction(account):
    try:
        log(f"  Preparing self-transaction for {account.address[:10]}...", Fore.CYAN)
        nonce     = get_nonce(account.address)
        gas_price = get_gas_price()
        tx = {
            "nonce":    nonce,
            "to":       account.address,
            "value":    0,
            "gas":      21000,
            "gasPrice": gas_price,
            "chainId":  CHAIN_ID,
            "data":     b"",
        }
        signed  = account.sign_transaction(tx)
        raw_hex = "0x" + signed.raw_transaction.hex()
        result  = rpc_call("eth_sendRawTransaction", [raw_hex])
        if result and "result" in result:
            tx_hash = result["result"]
            log(f"  TX sent! Hash: {tx_hash}", Fore.GREEN)
            log(f"  Explorer: {EXPLORER_URL}/tx/{tx_hash}", Fore.YELLOW)
            send_telegram(f"Arc Bot - TX sent!\nWallet: {account.address}\nHash: {tx_hash}\nExplorer: {EXPLORER_URL}/tx/{tx_hash}")
            return tx_hash
        else:
            error = result.get("error", {}).get("message", "Unknown") if result else "No response"
            log(f"  TX failed: {error}", Fore.RED)
            send_telegram(f"Arc Bot - TX failed!\nWallet: {account.address}\nError: {error}")
            return None
    except Exception as e:
        log(f"  Unexpected error: {e}", Fore.RED)
        send_telegram(f"Arc Bot - Exception!\nWallet: {account.address}\nError: {e}")
        return None

def load_wallets():
    wallets = []
    i = 1
    while True:
        key = os.getenv(f"PRIVATE_KEY_{i}")
        if not key:
            break
        wallets.append(Account.from_key(key))
        i += 1
    if not wallets:
        key = os.getenv("PRIVATE_KEY")
        if key and key != "your_private_key_here":
            wallets.append(Account.from_key(key))
    return wallets

def run_bot():
    log("=" * 55, Fore.CYAN)
    log("Starting daily activity cycle...", Fore.CYAN)
    result = rpc_call("net_version")
    if not result or "result" not in result:
        log("Cannot connect to Arc Testnet RPC!", Fore.RED)
        send_telegram("Arc Bot - RPC connection failed!")
        return
    chain_id = int(result["result"])
    log(f"Connected to Arc Testnet (Chain ID: {chain_id})", Fore.GREEN)
    block = rpc_call("eth_blockNumber")
    if block and "result" in block:
        log(f"Latest Block: #{int(block['result'], 16)}", Fore.YELLOW)
    log(f"Gas Price: {get_gas_price() / 1e9:.4f} Gwei", Fore.YELLOW)
    wallets = load_wallets()
    if not wallets:
        log("No private keys found in .env!", Fore.RED)
        return
    log(f"Loaded {len(wallets)} wallet(s)", Fore.CYAN)
    success = 0
    for idx, account in enumerate(wallets, start=1):
        log(f"\n[Wallet {idx}/{len(wallets)}] {account.address}", Fore.CYAN)
        balance = get_balance(account.address)
        log(f"  Balance: {balance / 1e18:.6f} ETH", Fore.YELLOW)
        if balance == 0:
            log("  Balance is 0 - skipping (get tokens from faucet.circle.com)", Fore.YELLOW)
            continue
        tx = send_transaction(account)
        if tx:
            success += 1
        if idx < len(wallets):
            time.sleep(2)
    log(f"\nCycle complete! {success}/{len(wallets)} wallet(s) active.", Fore.GREEN)
    log(f"Next run in {INTERVAL_HRS} hour(s).", Fore.CYAN)
    log("=" * 55, Fore.CYAN)

def main():
    show_banner()
    log("Bot started!", Fore.GREEN)
    send_telegram("Arc Testnet Bot started!")
    run_bot()
    schedule.every(INTERVAL_HRS).hours.do(run_bot)
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()import os
import time
import schedule
import requests
import logging
from eth_account import Account
from dotenv import load_dotenv
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
load_dotenv()

RPC_URL      = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")
CHAIN_ID     = int(os.getenv("CHAIN_ID", "5042002"))
EXPLORER_URL = os.getenv("EXPLORER_URL", "https://testnet.arcscan.app")
TG_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TG_CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID", "")
INTERVAL_HRS = int(os.getenv("INTERVAL_HOURS", "24"))
MAX_RETRIES  = int(os.getenv("MAX_RETRIES", "3"))
RETRY_DELAY  = int(os.getenv("RETRY_DELAY_SEC", "5"))

logging.basicConfig(
    filename="bot_activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log(msg, color=Fore.WHITE):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{color}[{timestamp}] {msg}{Style.RESET_ALL}")
    logging.info(msg)

def show_banner():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║        ARC TESTNET ACTIVITY BOT v2.0             ║
║   Multi-Wallet · Retry Logic · Telegram Alerts   ║
╚══════════════════════════════════════════════════╝
""" + Style.RESET_ALL)

def send_telegram(msg: str):
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        return
    try:
        url = f"https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage"
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": msg}, timeout=10)
    except Exception as e:
        log(f"Telegram notification failed: {e}", Fore.YELLOW)

def rpc_call(method, params=[], retries=MAX_RETRIES):
    payload = {"jsonrpc": "2.0", "method": method, "params": params, "id": 1}
    for attempt in range(1, retries + 1):
        try:
            response = requests.post(RPC_URL, json=payload, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            log(f"RPC call failed (attempt {attempt}/{retries}): {e}", Fore.YELLOW)
            if attempt < retries:
                time.sleep(RETRY_DELAY)
    log(f"RPC call '{method}' failed after {retries} attempts.", Fore.RED)
    return None

def get_balance(address):
    result = rpc_call("eth_getBalance", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_nonce(address):
    result = rpc_call("eth_getTransactionCount", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_gas_price():
    result = rpc_call("eth_gasPrice")
    if result and "result" in result:
        return int(result["result"], 16)
    return 20_000_000_000

def send_transaction(account):
    try:
        log(f"  Preparing self-transaction for {account.address[:10]}...", Fore.CYAN)
        nonce     = get_nonce(account.address)
        gas_price = get_gas_price()
        tx = {
            "nonce":    nonce,
            "to":       account.address,
            "value":    0,
            "gas":      21000,
            "gasPrice": gas_price,
            "chainId":  CHAIN_ID,
            "data":     b"",
        }
        signed  = account.sign_transaction(tx)
        raw_hex = "0x" + signed.raw_transaction.hex()
        result  = rpc_call("eth_sendRawTransaction", [raw_hex])
        if result and "result" in result:
            tx_hash = result["result"]
            log(f"  TX sent! Hash: {tx_hash}", Fore.GREEN)
            log(f"  Explorer: {EXPLORER_URL}/tx/{tx_hash}", Fore.YELLOW)
            send_telegram(f"Arc Bot - TX sent!\nWallet: {account.address}\nHash: {tx_hash}\nExplorer: {EXPLORER_URL}/tx/{tx_hash}")
            return tx_hash
        else:
            error = result.get("error", {}).get("message", "Unknown") if result else "No response"
            log(f"  TX failed: {error}", Fore.RED)
            send_telegram(f"Arc Bot - TX failed!\nWallet: {account.address}\nError: {error}")
            return None
    except Exception as e:
        log(f"  Unexpected error: {e}", Fore.RED)
        send_telegram(f"Arc Bot - Exception!\nWallet: {account.address}\nError: {e}")
        return None

def load_wallets():
    wallets = []
    i = 1
    while True:
        key = os.getenv(f"PRIVATE_KEY_{i}")
        if not key:
            break
        wallets.append(Account.from_key(key))
        i += 1
    if not wallets:
        key = os.getenv("PRIVATE_KEY")
        if key and key != "your_private_key_here":
            wallets.append(Account.from_key(key))
    return wallets

def run_bot():
    log("=" * 55, Fore.CYAN)
    log("Starting daily activity cycle...", Fore.CYAN)
    result = rpc_call("net_version")
    if not result or "result" not in result:
        log("Cannot connect to Arc Testnet RPC!", Fore.RED)
        send_telegram("Arc Bot - RPC connection failed!")
        return
    chain_id = int(result["result"])
    log(f"Connected to Arc Testnet (Chain ID: {chain_id})", Fore.GREEN)
    block = rpc_call("eth_blockNumber")
    if block and "result" in block:
        log(f"Latest Block: #{int(block['result'], 16)}", Fore.YELLOW)
    log(f"Gas Price: {get_gas_price() / 1e9:.4f} Gwei", Fore.YELLOW)
    wallets = load_wallets()
    if not wallets:
        log("No private keys found in .env!", Fore.RED)
        return
    log(f"Loaded {len(wallets)} wallet(s)", Fore.CYAN)
    success = 0
    for idx, account in enumerate(wallets, start=1):
        log(f"\n[Wallet {idx}/{len(wallets)}] {account.address}", Fore.CYAN)
        balance = get_balance(account.address)
        log(f"  Balance: {balance / 1e18:.6f} ETH", Fore.YELLOW)
        if balance == 0:
            log("  Balance is 0 - skipping (get tokens from faucet.circle.com)", Fore.YELLOW)
            continue
        tx = send_transaction(account)
        if tx:
            success += 1
        if idx < len(wallets):
            time.sleep(2)
    log(f"\nCycle complete! {success}/{len(wallets)} wallet(s) active.", Fore.GREEN)
    log(f"Next run in {INTERVAL_HRS} hour(s).", Fore.CYAN)
    log("=" * 55, Fore.CYAN)

def main():
    show_banner()
    log("Bot started!", Fore.GREEN)
    send_telegram("Arc Testnet Bot started!")
    run_bot()
    schedule.every(INTERVAL_HRS).hours.do(run_bot)
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
