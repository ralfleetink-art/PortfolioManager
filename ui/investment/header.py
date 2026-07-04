import streamlit as st

from ui.utils import format_date, status_icon


def show_investment_header(contract):
    """
    Zeigt den Kopf eines Investments.
    """

    title = (
        f"{contract['platform']} · "
        f"{contract['product']} · "
        f"{contract['partner']} · "
        f"{contract['asset']}"
    )

    st.markdown(f"#### {title}")

    if contract["status"] == "Aktiv":
        date_text = (
            f"📅 Aktiv von: "
            f"{format_date(contract['start_date'])}"
        )
    else:
        date_text = (
            f"📅 Aktiv von: "
            f"{format_date(contract['start_date'])}"
            f" bis "
            f"{format_date(contract['end_date'])}"
        )

    st.write(
        f"{status_icon(contract['status'])} "
        f"{contract['status']}   •   "
        f"{date_text}"
    )

    if contract["note"]:
        st.caption(contract["note"])