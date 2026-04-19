import os
import requests
from dotenv import load_dotenv
from eth_account import Account
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)
load_dotenv()

FAUCET_URL = "https://faucet.circle.com"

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

def claim_faucet(address):
    try:
        response = requests.post(
            f"{FAUCET_URL}/api/faucet",
            json={"address": address, "chain": "arc-testnet"},
            timeout=15
        )
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.text
    except Exception as e:
        return False, str(e)

def main():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║           ARC FAUCET CLAIMER                     ║
╚══════════════════════════════════════════════════╝
""")
    wallets = load_wallets()
    if not wallets:
        print(f"{Fore.RED}No wallets found in .env!")
        return

    print(f"{Fore.YELLOW}Found {len(wallets)} wallet(s) — starting claims...\n")

    for i, wallet in enumerate(wallets, 1):
        print(f"{Fore.CYAN}[Wallet {i}] {wallet.address}")
        success, result = claim_faucet(wallet.address)
        if success:
            print(f"  {Fore.GREEN}Claimed successfully! ✅")
        else:
            print(f"  {Fore.RED}Claim failed: {result}")
            print(f"  {Fore.YELLOW}Try manually: {FAUCET_URL}")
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

FAUCET_URL = "https://faucet.circle.com"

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

def claim_faucet(address):
    try:
        response = requests.post(
            f"{FAUCET_URL}/api/faucet",
            json={"address": address, "chain": "arc-testnet"},
            timeout=15
        )
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.text
    except Exception as e:
        return False, str(e)

def main():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════╗
║           ARC FAUCET CLAIMER                     ║
╚══════════════════════════════════════════════════╝
""")
    wallets = load_wallets()
    if not wallets:
        print(f"{Fore.RED}No wallets found in .env!")
        return

    print(f"{Fore.YELLOW}Found {len(wallets)} wallet(s) — starting claims...\n")

    for i, wallet in enumerate(wallets, 1):
        print(f"{Fore.CYAN}[Wallet {i}] {wallet.address}")
        success, result = claim_faucet(wallet.address)
        if success:
            print(f"  {Fore.GREEN}Claimed successfully! ✅")
        else:
            print(f"  {Fore.RED}Claim failed: {result}")
            print(f"  {Fore.YELLOW}Try manually: {FAUCET_URL}")
        print()

if __name__ == "__main__":
    main()
