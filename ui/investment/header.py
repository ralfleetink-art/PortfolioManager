import streamlit as st

from ui.utils import format_date, status_icon


def show_investment_header(contract):
    """
    Zeigt den Kopf eines Investments.
    """

    title_parts = [
        contract["platform"],
        contract["product"],
    ]

    if contract["partner"]:
        title_parts.append(contract["partner"])

    title_parts.append(contract["asset"])

    title = " · ".join(title_parts)

    st.markdown(f"#### {title}")

    if contract["status"] == "Aktiv":
        date_text = (
            f"Vertragslaufzeit von: "
            f"{format_date(contract['start_date'])} "
            f"bis -"
        )
    else:
        date_text = (
            f"Vertragslaufzeit von: "
            f"{format_date(contract['start_date'])} "
            f"bis "
            f"{format_date(contract['end_date'])}"
        )

    st.write(
        f"{status_icon(contract['status'])} "
        f"{contract['status']}   •   "
        f"{date_text}"
    )

    if contract["note"]:
        st.caption(contract["note"])