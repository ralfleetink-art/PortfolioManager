import pandas as pd
import streamlit as st

from services.wallet_movement_service import list_wallet_movements
from ui.messages import show_info
from ui.utils import (
    format_amount,
    format_date,
    movement_icon,
    wallet_icon,
)


def show_wallet_movements(contract_id):
    st.markdown("##### 💰 Buchungen")

    movements = list_wallet_movements(contract_id=contract_id)

    if not movements:
        show_info("Für dieses Investment existieren noch keine Buchungen.")
        return

    rows = []

    for movement in movements:
        rows.append(
            {
                "📅 Datum": format_date(movement["date"]),
                "Art": (
                    f"{movement_icon(movement['movement_type'])} "
                    f"{movement['movement_type']}"
                ),
                "Betrag": format_amount(
                    movement["amount"],
                    movement["asset"],
                ),
                "Verlauf": (
                    f"{wallet_icon(movement['from_wallet_type'])} "
                    f"{movement['from_wallet']}"
                    " → "
                    f"{wallet_icon(movement['to_wallet_type'])} "
                    f"{movement['to_wallet']}"
                ),
            }
        )

    df = pd.DataFrame(rows)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )