import streamlit as st

from services.contract_service import list_active_contracts
from services.product_service import list_active_products
from services.wallet_service import list_wallets
from ui.cards import show_summary_card
from ui.messages import show_error, show_info, show_success
from ui.sections import show_section
from use_cases.invest import invest


st.caption("💰 Investieren")
show_section("➕ Investment anlegen")


if "invest_form_version" not in st.session_state:
    st.session_state["invest_form_version"] = 0

if st.session_state.pop("invest_saved", False):
    show_success("Investition wurde gespeichert.")


def reset_form():
    st.session_state["invest_form_version"] += 1


def list_source_wallets():
    return [
        wallet
        for wallet in list_wallets()
        if wallet["active"] and wallet["wallet_type"] != "Plattform"
    ]


products = list_active_products()
wallets = list_source_wallets()
token = st.session_state["invest_form_version"]

if not products:
    show_info("Es sind noch keine aktiven Produkte vorhanden.")

elif not wallets:
    show_info("Es ist noch keine aktive Quellwallet vorhanden.")

else:
    show_section("📦 Auswahl")

    selected_product = st.selectbox(
        "In welches Produkt möchtest du investieren?",
        products,
        index=None,
        placeholder="Produkt auswählen",
        format_func=lambda product: product["name"],
        key=f"invest_product_{token}",
    )

    selected_wallet = st.selectbox(
        "Von welcher Wallet kommt das Kapital?",
        wallets,
        index=None,
        placeholder="Quellwallet auswählen",
        format_func=lambda wallet: f'{wallet["name"]} · {wallet["asset"]}',
        key=f"invest_wallet_{token}",
    )

    investment_action = "new"
    selected_contract_id = None

    if selected_product and selected_wallet:
        show_summary_card(
            "📋 Investmentübersicht",
            [
                ("Produkt", selected_product["name"]),
                ("Plattform", selected_product["platform"]),
                ("Partner", selected_product["partner"]),
                ("Quellwallet", selected_wallet["name"]),
                ("Asset", selected_wallet["asset"]),
            ],
        )

        active_contracts = list_active_contracts(
            product_id=selected_product["id"],
            asset_id=selected_wallet["asset_id"],
        )

        show_section("💼 Investment")

        if active_contracts:
            investment_action_label = st.radio(
                "Was möchtest du tun?",
                [
                    "Neues Investment anlegen",
                    "Bestehendes Investment erhöhen",
                ],
                horizontal=True,
                key=f"invest_action_{token}",
            )

            if investment_action_label == "Bestehendes Investment erhöhen":
                investment_action = "increase"

                selected_contract = st.selectbox(
                    "Welches Investment möchtest du erhöhen?",
                    active_contracts,
                    index=None if len(active_contracts) > 1 else 0,
                    placeholder="Investment auswählen",
                    format_func=lambda contract: (
                        f'{contract["number"]} · '
                        f'{contract["product"]} · '
                        f'{contract["asset"]}'
                    ),
                    key=f"invest_contract_{token}",
                )

                if selected_contract:
                    selected_contract_id = selected_contract["id"]
        else:
            show_info(
                "Es existiert noch kein aktives Investment für dieses Produkt "
                "und Asset. Es wird ein neues Investment angelegt."
            )

        show_section("💼 Buchung")

        form_key = f"invest_booking_form_{token}"

        with st.form(form_key):
            amount = st.number_input(
                "Betrag",
                min_value=0.01,
                step=0.01,
                value=0.01,
            )

            booking_date = st.date_input(
                "Buchungsdatum",
                format="DD.MM.YYYY",
            )

            note = st.text_area(
                "Bemerkung",
                value="",
                placeholder="Optional",
            )

            button_col1, button_col2, _ = st.columns([3, 2, 5])

            with button_col1:
                submitted = st.form_submit_button("💾 Investition speichern")

            with button_col2:
                cancelled = st.form_submit_button("❌ Abbrechen")

        if cancelled:
            reset_form()
            st.rerun()

        if submitted:
            if investment_action == "increase" and not selected_contract_id:
                show_error("Bitte ein bestehendes Investment auswählen.")
            else:
                success, message = invest(
                    product_id=selected_product["id"],
                    from_wallet_id=selected_wallet["id"],
                    amount=amount,
                    booking_date=booking_date,
                    investment_action=investment_action,
                    contract_id=selected_contract_id,
                    note=note,
                )

                if success:
                    st.session_state["invest_saved"] = True
                    reset_form()
                    st.rerun()
                else:
                    show_error(message)