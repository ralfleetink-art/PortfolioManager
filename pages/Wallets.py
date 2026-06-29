import streamlit as st

from services.wallet_service import (
    create_wallet,
    get_wallet,
    list_wallets,
    update_wallet,
)


WALLET_TYPES = [
    "Plattform",
    "Exchange",
    "Eigenes Wallet",
    "Bank",
    "Sonstiges",
]


st.title("🏦 Wallets")

if "wallet_message" in st.session_state:
    st.success(st.session_state.wallet_message)
    del st.session_state.wallet_message

if "edit_wallet_id" not in st.session_state:
    st.session_state.edit_wallet_id = None


def start_edit(wallet_id):
    st.session_state.edit_wallet_id = wallet_id


def cancel_edit():
    st.session_state.edit_wallet_id = None


edit_mode = st.session_state.edit_wallet_id is not None
wallet = get_wallet(st.session_state.edit_wallet_id) if edit_mode else None

if edit_mode and not wallet:
    st.error("Die Wallet wurde nicht gefunden.")
    cancel_edit()
    st.rerun()


st.subheader("✏️ Wallet bearbeiten" if edit_mode else "➕ Neue Wallet")

with st.form("wallet_form"):
    name = st.text_input(
        "Wie heißt die Wallet?",
        value=wallet["name"] if wallet else "",
        placeholder="z. B. Bitget, Ledger, MetaMask, Sparkasse",
    )

    wallet_type = st.selectbox(
        "Welche Art von Wallet ist das?",
        WALLET_TYPES,
        index=WALLET_TYPES.index(wallet["wallet_type"]) if wallet else 0,
    )

    description = st.text_area(
        "Weitere Beschreibung",
        value=wallet["description"] if wallet else "",
        placeholder="Optional",
    )

    if edit_mode:
        active = st.radio(
            "Status",
            options=[True, False],
            index=0 if wallet["active"] else 1,
            format_func=lambda value: "Aktiv" if value else "Inaktiv",
            horizontal=True,
        )
    else:
        active = True

    submitted = st.form_submit_button(
        "💾 Änderungen speichern" if edit_mode else "💾 Speichern"
    )

    if submitted:
        if not name.strip():
            st.error("Bitte gib einen Namen ein.")
        else:
            if edit_mode:
                success, message = update_wallet(
                    wallet_id=wallet["id"],
                    name=name,
                    wallet_type=wallet_type,
                    description=description,
                    active=active,
                )
            else:
                success, message = create_wallet(
                    name=name,
                    wallet_type=wallet_type,
                    description=description,
                )

            if success:
                st.session_state.wallet_message = message
                cancel_edit()
                st.rerun()
            else:
                st.error(message)

if edit_mode:
    if st.button("❌ Abbrechen"):
        cancel_edit()
        st.rerun()


st.divider()
st.subheader("📋 Wallets")

wallets = list_wallets()

if not wallets:
    st.info("Noch keine Wallets vorhanden.")
else:
    for item in wallets:
        status = "🟢 Aktiv" if item["active"] else "🔴 Inaktiv"

        col1, col2, col3 = st.columns([5, 2, 2])

        with col1:
            st.markdown(f"**🏦 {item['name']}**")

        with col2:
            st.markdown(f"Status: {status}")

        with col3:
            if st.button("✏️ Bearbeiten", key=f"edit_wallet_{item['id']}"):
                start_edit(item["id"])
                st.rerun()

        st.write(f"**Typ:** {item['wallet_type']}")

        if item["description"]:
            st.write(f"**Beschreibung:** {item['description']}")

        st.divider()