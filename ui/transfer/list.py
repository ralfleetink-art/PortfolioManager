import streamlit as st

from services.wallet_movement_service import list_wallet_movements

from ui.transfer.filters import show_transfer_filters
from ui.transfer.filtering import filter_wallet_movements
from ui.transfer.table import show_transfer_table


def show_transfer_list():
    st.markdown("##### 📄 Walletbewegungen")

    """
    Zeigt die Walletbewegungen an.

    Rückgabe:
        ID der ausgewählten Walletbewegung oder None.
    """

    movements = list_wallet_movements()

    filters = show_transfer_filters(
        movements,
    )

    filtered_movements = filter_wallet_movements(
        movements,
        filters,
    )

    return show_transfer_table(
        filtered_movements,
    )