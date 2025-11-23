"""
etherscan_token_balance.py
A simple script to query Ethereum wallet balance & ERC20 token balance using Etherscan API.

Author: 李立誠
"""

import requests

ETHERSCAN_API_KEY = "YOUR_API_KEY"   # Replace with your key if needed


def get_eth_balance(address):
    url = (
        f"https://api.etherscan.io/api"
        f"?module=account&action=balance&address={address}"
        f"&tag=latest&apikey={ETHERSCAN_API_KEY}"
    )
    response = requests.get(url).json()
    wei = int(response["result"])
    eth = wei / 1e18
    return eth


def get_erc20_balance(address, token_contract):
    url = (
        f"https://api.etherscan.io/api"
        f"?module=account&action=tokenbalance&contractaddress={token_contract}"
        f"&address={address}&tag=latest&apikey={ETHERSCAN_API_KEY}"
    )
    response = requests.get(url).json()
    balance = int(response["result"])
    return balance


if __name__ == "__main__":
    test_address = "0x000000000000000000000000000000000000dead"
    usdt_contract = "0xdAC17F958D2ee523a2206206994597C13D831ec7"

    eth_balance = get_eth_balance(test_address)
    usdt_balance = get_erc20_balance(test_address, usdt_contract)

    print("=== Etherscan API Demo ===")
    print(f"Address: {test_address}")
    print(f"ETH Balance: {eth_balance} ETH")
    print(f"USDT Balance (raw): {usdt_balance}")
    print("Program finished successfully.")
