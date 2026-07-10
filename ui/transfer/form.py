import streamlit as st


def show_transfer_form(
    from_wallet,
    target_wallets,
    values,
    edit_mode=False,
    form_key="transfer_form",
):
    with st.form(form_key):

        if target_wallets:

            to_wallet = st.selectbox(
                "Zielwallet",
                options=target_wallets,
                index=_wallet_index(
                    target_wallets,
                    values.get("to_wallet_id"),
                ),
                format_func=lambda wallet: (
                    f'{wallet["name"]} · {wallet["asset"]}'
                ),
            )

        else:

            st.warning("Keine passende Zielwallet vorhanden.")
            to_wallet = None

        amount = st.number_input(
            "Betrag",
            min_value=0.01,
            value=values.get("amount", 0.01),
            step=0.01,
        )

        booking_date = st.date_input(
            "Buchungsdatum",
            value=values.get("booking_date"),
            format="DD.MM.YYYY",
        )

        note = st.text_input(
    "Bemerkung",
    value=values.get("note", ""),
    placeholder="Optional",

        )

        col1, col2, _ = st.columns([3, 2, 5])

        with col1:
            submitted = st.form_submit_button(
                "💾 Änderungen speichern"
                if edit_mode
                else "💾 Transfer speichern",
                disabled=to_wallet is None,
            )

        with col2:
            cancelled = st.form_submit_button(
                "❌ Eingabe abbrechen"
                if edit_mode
                else "❌ Abbrechen"
            )

    values = {
        "from_wallet_id": (
            from_wallet["id"]
            if from_wallet
            else None
        ),
        "to_wallet_id": (
            to_wallet["id"]
            if to_wallet
            else None
        ),
        "amount": amount,
        "booking_date": booking_date,
        "note": note,
    }

    return submitted, cancelled, values


def _wallet_index(wallets, wallet_id):
    if wallet_id is None:
        return 0

    for index, wallet in enumerate(wallets):
        if wallet["id"] == wallet_id:
            return index

    return 0