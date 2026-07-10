import pandas as pd
import streamlit as st

from ui.messages import show_info
from ui.utils import format_amount, format_date, wallet_icon


def show_transfer_table(movements):
    st.markdown("##### 📄 Walletbewegungen")

    st.caption(
        f"Walletbewegungen: {len(movements)}"
    )

    if not movements:
        show_info("Keine Walletbewegungen gefunden.")
        return None

    rows = []

    for movement in movements:
        rows.append(
            {
                "ID": movement["id"],
                "Status": movement["status"],
                "Datum": format_date(
                    movement["date"]
                ),
                "Richtung": movement["direction"],
                "Von": (
                    f"{wallet_icon(movement['from_wallet_type'])} "
                    f"{movement['from_wallet']}"
                ),
                "Nach": (
                    f"{wallet_icon(movement['to_wallet_type'])} "
                    f"{movement['to_wallet']}"
                ),
                "Betrag": format_amount(
                    movement["amount"],
                    movement["asset"],
                ),
            }
        )

    df = pd.DataFrame(rows)

    selection = st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        on_select="rerun",
        selection_mode="single-row",
        key="wallet_movement_table",
        column_config={
            "ID": None,
            "Status": st.column_config.TextColumn(
                width="small",
            ),
            "Datum": st.column_config.TextColumn(
                width="small",
            ),
            "Richtung": st.column_config.TextColumn(
                width="small",
            ),
            "Betrag": st.column_config.TextColumn(
                width="small",
            ),
        },
    )

    selected_rows = selection.selection.rows

    if not selected_rows:
        return None

    movement = movements[selected_rows[0]]

    if movement["movement_type"] != "Transfer":
        show_info(
            "Investment-Walletbewegungen können hier nicht bearbeitet werden."
        )
        return "RESET"

    return movement["id"]