import streamlit as st

from config import APP_NAME, VERSION

st.set_page_config(
    page_title=APP_NAME,
    page_icon="📊",
    layout="wide"
)

st.title(APP_NAME)
st.caption(f"Version {VERSION}")

st.divider()

st.subheader("Cockpit")

st.write(
    """
    Willkommen im Portfolio Manager.

    Diese Anwendung verwaltet:
    - Wallets
    - Assets
    - Plattformen
    - Partner
    - Produkte
    - Investments
    - Gewinne
    - Entnahmen
    """
)

st.info("Nächster Schritt: Investment-Erfassung.")