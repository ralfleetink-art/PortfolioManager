import streamlit as st


def show_transfer_summary(
    from_wallet,
    to_wallet,
):
    if not from_wallet or not to_wallet:
        return

    st.markdown(
        (
            f"**📋 Transferübersicht:** "
            f"{from_wallet['name']} "
            f"→ {to_wallet['name']} "
            f"· {from_wallet['asset']}"
        )
    )