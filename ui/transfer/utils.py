def get_target_wallets(wallets, from_wallet):
    """
    Ermittelt die zulässigen Zielwallets für einen Transfer.

    Regeln:
    - nicht dieselbe Wallet
    - gleiches Asset
    """

    if not from_wallet:
        return []

    return [
        wallet
        for wallet in wallets
        if (
            wallet["id"] != from_wallet["id"]
            and wallet["asset_id"] == from_wallet["asset_id"]
        )
    ]