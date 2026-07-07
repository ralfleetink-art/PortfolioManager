import streamlit as st

from services.contract_service import (
    get_contract_filters,
    list_contracts,
)

from ui.messages import show_info
from ui.sections import show_section

from ui.investment.filters import show_investment_filters
from ui.investment.header import show_investment_header
from ui.investment.movements import show_wallet_movements


st.caption("📄 Investments")

show_section("Investmentübersicht")

filters = get_contract_filters()

selected_filters = show_investment_filters(filters)

contracts = list_contracts(
    status=selected_filters["status"],
    platform=selected_filters["platform"],
    asset=selected_filters["asset"],
)

st.divider()

if not contracts:
    show_info("Keine Investments gefunden.")
    st.stop()

for contract in contracts:

    show_investment_header(contract)

    show_wallet_movements(contract["id"])

    st.divider()