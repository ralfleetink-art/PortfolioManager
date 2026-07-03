import streamlit as st
from html import escape

from services.asset_service import list_active_assets
from services.wallet_service import (
    create_wallet,
    get_wallet,
    list_platforms,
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


st.caption("🏦 Wallets")


if "edit_wallet_id" not in st.session_state:
    st.session_state.edit_wallet_id = None

if "wallet_form_version" not in st.session_state:
    st.session_state.wallet_form_version = 0

if "wallet_message" in st.session_state:
    st.markdown(
        f"""
        <div style="
            background:#eef7ee;
            border:1px solid #cfe8cf;
            padding:7px 10px;
            margin:6px 0 12px 0;
            border-radius:4px;
            font-size:0.9rem;
        ">
            ✅ {escape(st.session_state.wallet_message)}
        </div>
        """,
        unsafe_allow_html=True,
    )
    del st.session_state.wallet_message


query_wallet_id = st.query_params.get("edit_wallet_id")
if query_wallet_id:
    try:
        st.session_state.edit_wallet_id = int(query_wallet_id)
        st.query_params.clear()
        st.rerun()
    except ValueError:
        st.query_params.clear()


def cancel_edit():
    st.session_state.edit_wallet_id = None


def reset_form():
    st.session_state.wallet_form_version += 1


def show_field(label, value):
    value = escape(str(value)) if value else "-"
    label = escape(str(label))

    st.markdown(
        f"""
        <div style="line-height:1.2; margin:0 0 2px 0; font-size:0.92rem;">
            <span style="display:inline-block; width:150px; color:#666;">{label}</span>
            <span>{value}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_wallet_header(item):
    status = "🟢 Aktiv" if item["active"] else "🔴 Inaktiv"
    name = escape(item["name"])

    st.markdown(
        f"""
        <div style="
            background:#f2f2f2;
            border:1px solid #d8d8d8;
            border-radius:4px;
            padding:7px 10px;
            margin:16px 0 5px 0;
            display:flex;
            align-items:center;
            justify-content:space-between;
            font-size:0.95rem;
        ">
            <div style="font-weight:600;">{name}</div>
            <div style="display:flex; gap:26px; align-items:center;">
                <span>Status: {status}</span>
                <a href="?edit_wallet_id={item['id']}" style="
                    text-decoration:none;
                    color:#1f77b4;
                    font-weight:500;
                ">✏️ Bearbeiten</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


edit_mode = st.session_state.edit_wallet_id is not None
wallet = get_wallet(st.session_state.edit_wallet_id) if edit_mode else None

if edit_mode and not wallet:
    st.error("⚠️ Die Wallet wurde nicht gefunden.")
    cancel_edit()
    st.rerun()


assets = list_active_assets()
asset_options = [{"id": None, "label": "Bitte auswählen"}] + [
    {"id": asset["id"], "label": f'{asset["symbol"]} - {asset["name"]}'}
    for asset in assets
]

platforms = list_platforms()
platform_options = [{"id": None, "name": "Bitte auswählen"}] + platforms


st.markdown("#### ✏️ Wallet bearbeiten" if edit_mode else "#### ➕ Wallet anlegen")


form_token = f"{st.session_state.edit_wallet_id or 'new'}_{st.session_state.wallet_form_version}"

wallet_type = st.selectbox(
    "Welche Art von Wallet ist das?",
    WALLET_TYPES,
    index=WALLET_TYPES.index(wallet["wallet_type"]) if wallet else 0,
    key=f"wallet_type_{form_token}",
)

asset_index = 0
if wallet:
    for index, asset in enumerate(asset_options):
        if asset["id"] == wallet["asset_id"]:
            asset_index = index
            break

selected_asset = st.selectbox(
    "Welches Asset enthält diese Wallet?",
    asset_options,
    index=asset_index,
    format_func=lambda asset: asset["label"],
    key=f"wallet_asset_{form_token}",
)

asset_id = selected_asset["id"]

platform_id = None

if wallet_type == "Plattform":
    current_platform_id = wallet["platform_id"] if wallet else None

    platform_index = 0
    for index, platform in enumerate(platform_options):
        if platform["id"] == current_platform_id:
            platform_index = index
            break

    selected_platform = st.selectbox(
        "Zu welcher Plattform gehört diese Wallet?",
        platform_options,
        index=platform_index,
        format_func=lambda platform: platform["name"],
        key=f"wallet_platform_{form_token}",
    )

    platform_id = selected_platform["id"]


form_key = f"wallet_form_{form_token}"

with st.form(form_key):
    name = st.text_input(
        "Wie heißt die Wallet?",
        value=wallet["name"] if wallet else "",
        placeholder="z. B. Bitget Spot USDT, Ledger BTC, Sparkasse EUR",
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

    button_col1, button_col2, _ = st.columns([3, 2, 5])

    with button_col1:
        submitted = st.form_submit_button(
            "💾 Änderungen speichern" if edit_mode else "💾 Wallet speichern"
        )

    with button_col2:
        cancelled = st.form_submit_button("❌ Abbrechen")

    if cancelled:
        cancel_edit()
        reset_form()
        st.rerun()

    if submitted:
        if not name.strip():
            st.error("⚠️ Bitte gib einen Namen ein.")
        elif asset_id is None:
            st.error("⚠️ Bitte wähle ein Asset aus.")
        elif wallet_type == "Plattform" and platform_id is None:
            st.error("⚠️ Bitte wähle die zugehörige Plattform aus.")
        else:
            if edit_mode:
                success, message = update_wallet(
                    wallet_id=wallet["id"],
                    name=name,
                    wallet_type=wallet_type,
                    asset_id=asset_id,
                    platform_id=platform_id,
                    description=description,
                    active=active,
                )
            else:
                success, message = create_wallet(
                    name=name,
                    wallet_type=wallet_type,
                    asset_id=asset_id,
                    platform_id=platform_id,
                    description=description,
                )

            if success:
                st.session_state.wallet_message = message
                cancel_edit()
                reset_form()
                st.rerun()
            else:
                st.error(f"⚠️ {message}")


st.divider()
st.markdown("#### 📋 Walletliste")

wallets = list_wallets()

if not wallets:
    st.info("ℹ️ Noch keine Wallets vorhanden.")
else:
    for item in wallets:
        show_wallet_header(item)

        show_field("Typ", item["wallet_type"])
        show_field("Asset", item["asset"])

        if item["platform"]:
            show_field("Plattform", item["platform"])

        if item["description"]:
            show_field("Beschreibung", item["description"])