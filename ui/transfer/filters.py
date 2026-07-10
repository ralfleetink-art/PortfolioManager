import streamlit as st


def show_transfer_filters(movements):
    investment_filter = st.selectbox(
        "Investment-Walletbewegungen",
        [
            "Ausklammern",
            "Einbeziehen",
        ],
        index=0,
        key="wallet_movement_investments",
    )

    show_investments = investment_filter == "Einbeziehen"

    available_movements = movements

    if not show_investments:
        available_movements = [
            movement
            for movement in movements
            if movement["movement_type"] == "Transfer"
        ]

    wallet_options = ["Alle"] + sorted(
        {
            wallet
            for movement in available_movements
            for wallet in (
                movement["from_wallet"],
                movement["to_wallet"],
            )
            if wallet
        }
    )

    asset_options = ["Alle"] + sorted(
        {
            movement["asset"]
            for movement in available_movements
        }
    )

    col1, col2 = st.columns(2)

    with col1:
        wallet = st.selectbox(
            "Wallet",
            wallet_options,
            key="wallet_movement_wallet",
        )

    with col2:
        direction = st.selectbox(
            "Richtung",
            [
                "Alle",
                "Eingang",
                "Ausgang",
            ],
            key="wallet_movement_direction",
        )

    col3, col4, col5 = st.columns(3)

    with col3:
        asset = st.selectbox(
            "Asset",
            asset_options,
            key="wallet_movement_asset",
        )

    with col4:
        date_from = st.date_input(
            "Von",
            value=None,
            format="DD.MM.YYYY",
            key="wallet_movement_date_from",
        )

    with col5:
        date_to = st.date_input(
            "Bis",
            value=None,
            format="DD.MM.YYYY",
            key="wallet_movement_date_to",
        )

    return {
        "wallet": wallet,
        "show_investments": show_investments,
        "direction": direction,
        "asset": asset,
        "date_from": date_from,
        "date_to": date_to,
    }