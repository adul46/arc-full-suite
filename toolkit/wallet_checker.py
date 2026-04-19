import os
import requests
from dotenv import load_dotenv
from eth_account import Account
from colorama import Fore, Style, init

init(autoreset=True)
load_dotenv()

RPC_URL = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")

def rpc_call(method, params=[]):
    payload = {"jsonrpc": "2.0", "method": method, "params": params, "id": 1}
    try:
        response = requests.post(RPC_URL, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")
        return None

def get_balance(address):
    result = rpc_call("eth_getBalance", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16) / 1e18
    return 0

def get_tx_count(address):
    result = rpc_call("eth_getTransactionCount", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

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

def main():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║           ARC WALLET CHECKER                     ║
╚══════════════════════════════════════════════════╝
""")
    wallets = load_wallets()
    if not wallets:
        print(f"{Fore.RED}No wallets found in .env!")
        return

    print(f"{'#':<4} {'Address':<44} {'Balance (ETH)':<16} {'TX Count'}")
    print("-" * 75)

    for i, wallet in enumerate(wallets, 1):
        balance  = get_balance(wallet.address)
        tx_count = get_tx_count(wallet.address)
        color    = Fore.GREEN if balance > 0 else Fore.RED
        print(f"{color}{i:<4} {wallet.address:<44} {balance:<16.6f} {tx_count}")

if __name__ == "__main__":
    main()
