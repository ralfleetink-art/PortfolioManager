import streamlit as st

from services.contract_service import get_contract_filters, list_contracts
from services.wallet_service import list_wallets
from ui.messages import show_error, show_info, show_success
from ui.sections import show_section
from ui.utils import format_amount, format_date
from use_cases.payout import payout


st.caption("💸 Investment-Auszahlung")
show_section("Investment-Auszahlung")


if "payout_form_version" not in st.session_state:
    st.session_state["payout_form_version"] = 0

if "payout_target_count" not in st.session_state:
    st.session_state["payout_target_count"] = 1

if st.session_state.pop("payout_saved", False):
    show_success("Investment-Auszahlung wurde gespeichert.")


def reset_form():
    st.session_state["payout_form_version"] += 1
    st.session_state["payout_target_count"] = 1


def investment_label(contract):
    return (
        f'Aktiv seit {format_date(contract["start_date"])} · '
        f'{contract["platform"]} · '
        f'{contract["product"]} · '
        f'{contract["partner"]} · '
        f'{contract["asset"]}'
    )


def is_origin_platform_wallet(wallet, contract):
    return (
        wallet["wallet_type"] == "Plattform"
        and wallet["platform"] == contract["platform"]
        and wallet["asset_id"] == contract["asset_id"]
    )


def movement_type_for_wallet(wallet, contract):
    if is_origin_platform_wallet(wallet, contract):
        return "Reinvestition"

    return "Auszahlung"


def movement_type_label(movement_type):
    if movement_type == "Reinvestition":
        return "🔄 Reinvestition"

    return "⬆️ Auszahlung"


def list_target_wallets(contract):
    result = []

    for wallet in list_wallets():
        if not wallet["active"]:
            continue

        if wallet["asset_id"] != contract["asset_id"]:
            continue

        if wallet["wallet_type"] == "Plattform":
            if is_origin_platform_wallet(wallet, contract):
                result.append(wallet)
        else:
            result.append(wallet)

    return sorted(result, key=lambda wallet: wallet["name"])


token = st.session_state["payout_form_version"]

filters = get_contract_filters()

st.markdown("##### 🔍 Filter")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    selected_platform_filter = st.selectbox(
        "Plattform",
        ["Alle", *filters["platforms"]],
        key=f"payout_filter_platform_{token}",
    )

with filter_col2:
    selected_asset_filter = st.selectbox(
        "Asset",
        ["Alle", *filters["assets"]],
        key=f"payout_filter_asset_{token}",
    )

contracts = list_contracts(
    status="Aktiv",
    platform=selected_platform_filter,
    asset=selected_asset_filter,
)

contracts = sorted(
    contracts,
    key=lambda contract: (
        contract["start_date"] is None,
        contract["start_date"],
        contract["platform"],
        contract["product"],
    ),
)

if not contracts:
    show_info("Keine aktiven Investments für diese Auswahl gefunden.")
    st.stop()


selected_contract = st.selectbox(
    "Welches Investment möchtest du auszahlen?",
    contracts,
    index=None,
    placeholder="Investment auswählen",
    format_func=investment_label,
    key=f"payout_contract_{token}",
)

if selected_contract:
    target_wallets = list_target_wallets(selected_contract)

    if not target_wallets:
        show_info("Es gibt keine aktive Zielwallet mit passendem Asset.")
        st.stop()

    booking_date = st.date_input(
        "Buchungsdatum",
        format="DD.MM.YYYY",
        key=f"payout_date_{token}",
    )

    target_entries = []
    selected_wallet_ids = []
    incomplete_entries = False

    for index in range(1, st.session_state["payout_target_count"] + 1):
        col1, col2 = st.columns([3, 2])

        with col1:
            selected_wallet = st.selectbox(
                f"Zielwallet {index}",
                target_wallets,
                index=None,
                placeholder="Zielwallet auswählen",
                format_func=lambda wallet: (
                    f'{wallet["name"]} · '
                    f'{wallet["wallet_type"]} · '
                    f'{wallet["asset"]}'
                ),
                key=f"payout_target_wallet_{index}_{token}",
            )

        with col2:
            target_amount = st.number_input(
                f"Betrag {index}",
                min_value=0.00,
                step=0.01,
                value=0.00,
                key=f"payout_target_amount_{index}_{token}",
            )

        if selected_wallet:
            movement_type = movement_type_for_wallet(
                selected_wallet,
                selected_contract,
            )

            st.caption(movement_type_label(movement_type))

        if selected_wallet and target_amount > 0:
            target_entries.append(
                {
                    "wallet_id": selected_wallet["id"],
                    "amount": target_amount,
                }
            )
            selected_wallet_ids.append(selected_wallet["id"])

        elif selected_wallet and target_amount == 0:
            incomplete_entries = True

        elif not selected_wallet and target_amount > 0:
            incomplete_entries = True

    add_col, remove_col, _ = st.columns([2, 2, 6])

    with add_col:
        if st.session_state["payout_target_count"] < 3:
            if st.button("➕ Zielwallet"):
                st.session_state["payout_target_count"] += 1
                st.rerun()

    with remove_col:
        if st.session_state["payout_target_count"] > 1:
            if st.button("➖ Zielwallet"):
                st.session_state["payout_target_count"] -= 1
                st.rerun()

    total_amount = sum(entry["amount"] for entry in target_entries)

    st.divider()

    st.markdown("##### Gesamtauszahlung")
    st.markdown(
        f"**{format_amount(total_amount, selected_contract['asset'])}**"
    )

    closes_contract = st.checkbox(
        "Investment nach dieser Auszahlung beenden",
        key=f"payout_closes_contract_{token}",
    )

    button_col1, button_col2, _ = st.columns([3, 2, 5])

    with button_col1:
        submitted = st.button("💾 Auszahlung speichern")

    with button_col2:
        cancelled = st.button("❌ Abbrechen")

    if cancelled:
        reset_form()
        st.rerun()

    if submitted:
        if not target_entries:
            show_error("Bitte mindestens eine Zielwallet mit Betrag angeben.")

        elif incomplete_entries:
            show_error("Bitte Zielwallet und Betrag vollständig erfassen.")

        elif len(selected_wallet_ids) != len(set(selected_wallet_ids)):
            show_error("Eine Zielwallet darf nur einmal verwendet werden.")

        else:
            success, message = payout(
                contract_id=selected_contract["id"],
                booking_date=booking_date,
                targets=target_entries,
                closes_contract=closes_contract,
            )

            if success:
                st.session_state["payout_saved"] = True
                reset_form()
                st.rerun()
            else:
                show_error(message)