import streamlit as st


def show_investment_actions(contract):
    col1, col2, col3 = st.columns([1, 1, 4])

    with col1:
        st.button(
            "💸 Auszahlung",
            key=f"withdraw_{contract['id']}",
            disabled=True,
        )

    with col2:
        st.button(
            "🔄 Reinvestition",
            key=f"reinvest_{contract['id']}",
            disabled=True,
        )