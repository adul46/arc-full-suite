import os
import requests
from dotenv import load_dotenv
from eth_account import Account
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
load_dotenv()

RPC_URL      = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")
EXPLORER_URL = os.getenv("EXPLORER_URL", "https://testnet.arcscan.app")

def rpc_call(method, params=[]):
    payload = {"jsonrpc": "2.0", "method": method, "params": params, "id": 1}
    try:
        response = requests.post(RPC_URL, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")
        return None

def get_tx_count(address):
    result = rpc_call("eth_getTransactionCount", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_latest_block():
    result = rpc_call("eth_blockNumber")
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
║             ARC TX TRACKER                       ║
╚══════════════════════════════════════════════════╝
""")
    latest_block = get_latest_block()
    print(f"{Fore.YELLOW}Latest Block: #{latest_block}\n")

    wallets = load_wallets()
    if not wallets:
        print(f"{Fore.RED}No wallets found in .env!")
        return

    for i, wallet in enumerate(wallets, 1):
        tx_count = get_tx_count(wallet.address)
        print(f"{Fore.CYAN}[Wallet {i}] {wallet.address}")
        print(f"  Total TXs : {Fore.GREEN}{tx_count}")
        print(f"  Explorer  : {Fore.YELLOW}{EXPLORER_URL}/address/{wallet.address}")
        print()

if __name__ == "__main__":
    main()import os
import requests
from dotenv import load_dotenv
from eth_account import Account
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
load_dotenv()

RPC_URL      = os.getenv("RPC_URL", "https://rpc.testnet.arc.network")
EXPLORER_URL = os.getenv("EXPLORER_URL", "https://testnet.arcscan.app")

def rpc_call(method, params=[]):
    payload = {"jsonrpc": "2.0", "method": method, "params": params, "id": 1}
    try:
        response = requests.post(RPC_URL, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")
        return None

def get_tx_count(address):
    result = rpc_call("eth_getTransactionCount", [address, "latest"])
    if result and "result" in result:
        return int(result["result"], 16)
    return 0

def get_latest_block():
    result = rpc_call("eth_blockNumber")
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
║             ARC TX TRACKER                       ║
╚══════════════════════════════════════════════════╝
""")
    latest_block = get_latest_block()
    print(f"{Fore.YELLOW}Latest Block: #{latest_block}\n")

    wallets = load_wallets()
    if not wallets:
        print(f"{Fore.RED}No wallets found in .env!")
        return

    for i, wallet in enumerate(wallets, 1):
        tx_count = get_tx_count(wallet.address)
        print(f"{Fore.CYAN}[Wallet {i}] {wallet.address}")
        print(f"  Total TXs : {Fore.GREEN}{tx_count}")
        print(f"  Explorer  : {Fore.YELLOW}{EXPLORER_URL}/address/{wallet.address}")
        print()

if __name__ == "__main__":
    main()
