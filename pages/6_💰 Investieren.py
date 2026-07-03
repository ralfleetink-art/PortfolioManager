import streamlit as st

from services.asset_service import list_active_assets
from services.contract_service import list_active_contracts
from services.product_service import list_active_products
from services.wallet_service import list_active_wallets
from use_cases.invest import invest


st.caption("💰 Investieren")
st.markdown("#### ➕ Investment anlegen")

if "invest_form_version" not in st.session_state:
    st.session_state["invest_form_version"] = 0

if st.session_state.pop("invest_saved", False):
    st.success("Investition wurde gespeichert.")

products = list_active_products()

if not products:
    st.info("Es sind noch keine aktiven Produkte vorhanden.")
    st.stop()

selected_product = st.selectbox(
    "In welches Produkt möchtest du investieren?",
    products,
    index=None,
    placeholder="Produkt auswählen",
    format_func=lambda product: product["name"],
)

if selected_product is None:
    st.stop()

st.markdown(
    f"""
    <div style="
        background:#f2f2f2;
        border:1px solid #d8d8d8;
        border-radius:4px;
        padding:10px 12px;
        margin:10px 0 20px 0;
        font-size:0.92rem;
    ">
        <div style="font-weight:600; font-size:1rem;">
            {selected_product["name"]}
        </div>
        <div style="margin-top:6px;">
            <strong>Plattform:</strong> {selected_product["platform"] or "-"}
        </div>
        <div>
            <strong>Partner:</strong> {selected_product["partner"] or "-"}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

assets = list_active_assets()

if not assets:
    st.info("Es sind noch keine aktiven Assets vorhanden.")
    st.stop()

selected_asset = st.selectbox(
    "Mit welchem Asset möchtest du investieren?",
    assets,
    index=None,
    placeholder="Asset auswählen",
    format_func=lambda asset: f'{asset["symbol"]} - {asset["name"]}',
)

if selected_asset is None:
    st.stop()

investment_mode = st.radio(
    "Wo soll investiert werden?",
    [
        "Neues Investment",
        "Bestehendes Investment erhöhen",
    ],
)

selected_contract_id = None

if investment_mode == "Bestehendes Investment erhöhen":
    contracts = list_active_contracts(
        product_id=selected_product["id"],
        asset_id=selected_asset["id"],
    )

    if not contracts:
        st.info("Für dieses Produkt und Asset existiert noch kein aktives Investment.")
        st.stop()

    selected_contract = st.selectbox(
        "Welches Investment möchtest du erhöhen?",
        contracts,
        index=None,
        placeholder="Investment auswählen",
        format_func=lambda contract: (
            f'{contract["number"]} · '
            f'{contract["product"]} · '
            f'{contract["asset"]}'
        ),
    )

    if selected_contract is None:
        st.stop()

    selected_contract_id = selected_contract["id"]

wallets = list_active_wallets(asset_id=selected_asset["id"])

source_wallets = [
    wallet for wallet in wallets
    if wallet["wallet_type"] != "Plattform"
]

if not source_wallets:
    st.info("Es ist keine aktive Quellwallet für dieses Asset vorhanden.")
    st.stop()

form_key = f'invest_form_{st.session_state["invest_form_version"]}'

with st.form(form_key):
    selected_from_wallet = st.selectbox(
        "Von welcher Wallet kommt das Kapital?",
        source_wallets,
        index=None,
        placeholder="Quellwallet auswählen",
        format_func=lambda wallet: f'{wallet["name"]} · {wallet["asset"]}',
    )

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
    st.session_state["invest_form_version"] += 1
    st.rerun()

if submitted:
    if selected_from_wallet is None:
        st.error("⚠️ Bitte eine Quellwallet auswählen.")
        st.stop()

    success, message = invest(
        product_id=selected_product["id"],
        asset_id=selected_asset["id"],
        amount=amount,
        from_wallet_id=selected_from_wallet["id"],
        booking_date=booking_date,
        contract_id=selected_contract_id,
        note=note,
    )

    if success:
        st.session_state["invest_saved"] = True
        st.session_state["invest_form_version"] += 1
        st.rerun()
    else:
        st.error(f"⚠️ {message}")