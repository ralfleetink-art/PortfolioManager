import streamlit as st
from html import escape

from services.product_service import (
    create_product,
    get_product,
    list_products,
    update_product,
)


st.caption("📦 Produkte")


if "edit_product_id" not in st.session_state:
    st.session_state.edit_product_id = None

if "product_form_version" not in st.session_state:
    st.session_state.product_form_version = 0

if "product_message" in st.session_state:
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
            ✅ {escape(st.session_state.product_message)}
        </div>
        """,
        unsafe_allow_html=True,
    )
    del st.session_state.product_message


query_product_id = st.query_params.get("edit_product_id")
if query_product_id:
    try:
        st.session_state.edit_product_id = int(query_product_id)
        st.query_params.clear()
        st.rerun()
    except ValueError:
        st.query_params.clear()


def cancel_edit():
    st.session_state.edit_product_id = None


def reset_form():
    st.session_state.product_form_version += 1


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


def show_product_header(item):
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
                <a href="?edit_product_id={item['id']}" style="
                    text-decoration:none;
                    color:#1f77b4;
                    font-weight:500;
                ">✏️ Bearbeiten</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def unique_values(products, field):
    values = []

    for product in products:
        value = product.get(field)
        if value and value not in values:
            values.append(value)

    return sorted(values)


edit_mode = st.session_state.edit_product_id is not None
product = get_product(st.session_state.edit_product_id) if edit_mode else None

if edit_mode and not product:
    st.error("⚠️ Das Produkt wurde nicht gefunden.")
    cancel_edit()
    st.rerun()


products = list_products()
platform_options = unique_values(products, "platform")
partner_options = unique_values(products, "partner")

st.markdown("#### ✏️ Produkt bearbeiten" if edit_mode else "#### ➕ Produkt anlegen")

form_key = f"product_form_{st.session_state.product_form_version}"

with st.form(form_key):
    name = st.text_input(
        "Wie heißt das Produkt?",
        value=product["name"] if product else "",
        placeholder="z. B. Alpha Target 200 %",
    )

    description = st.text_area(
        "Weitere Beschreibung",
        value=product["description"] if product else "",
        placeholder="Optional",
    )

    platform_name = st.selectbox(
        "Über welche Plattform läuft das Produkt?",
        options=platform_options,
        index=platform_options.index(product["platform"])
        if product and product["platform"] in platform_options
        else None,
        placeholder="Plattform auswählen oder neu eingeben",
        accept_new_options=True,
    )

    partner_name = st.selectbox(
        "Wer ist der Partner? (optional)",
        options=partner_options,
        index=partner_options.index(product["partner"])
        if product and product["partner"] in partner_options
        else None,
        placeholder="Partner auswählen oder neu eingeben",
        accept_new_options=True,
    )

    yield_parameter = st.text_input(
        "Wie entstehen die Erträge?",
        value=product["yield_parameter"] if product else "",
        placeholder="z. B. Performance, Festzins, Staking",
    )

    termination_parameter = st.text_input(
        "Wie endet das Produkt?",
        value=product["termination_parameter"] if product else "",
        placeholder="z. B. Zielwert 200 %, Laufzeit 90 Tage, Offen",
    )

    if edit_mode:
        active = st.radio(
            "Status",
            options=[True, False],
            index=0 if product["active"] else 1,
            format_func=lambda value: "Aktiv" if value else "Inaktiv",
            horizontal=True,
        )
    else:
        active = True

    button_col1, button_col2, _ = st.columns([3, 2, 5])

with button_col1:
    submitted = st.form_submit_button(
        "💾 Änderungen speichern" if edit_mode else "💾 Produkt speichern"
    )

with button_col2:
    cancelled = st.form_submit_button("❌ Abbrechen")

if cancelled:
    cancel_edit()
    reset_form()
    st.rerun()

    if submitted:
        platform_name = platform_name or ""
        partner_name = partner_name or ""

        if not name.strip():
            st.error("⚠️ Bitte gib einen Namen ein.")
        elif not platform_name.strip():
            st.error("⚠️ Bitte gib eine Plattform ein.")
        elif not yield_parameter.strip():
            st.error("⚠️ Bitte beschreibe, wie die Erträge entstehen.")
        elif not termination_parameter.strip():
            st.error("⚠️ Bitte beschreibe, wie das Investment endet.")
        else:
            if edit_mode:
                success, message = update_product(
                    product_id=product["id"],
                    name=name,
                    platform_name=platform_name,
                    partner_name=partner_name,
                    yield_parameter=yield_parameter,
                    termination_parameter=termination_parameter,
                    description=description,
                    active=active,
                )
            else:
                success, message = create_product(
                    name=name,
                    platform_name=platform_name,
                    partner_name=partner_name,
                    yield_parameter=yield_parameter,
                    termination_parameter=termination_parameter,
                    description=description,
                )

            if success:
                st.session_state.product_message = message
                cancel_edit()
                reset_form()
                st.rerun()
            else:
                st.error(f"⚠️ {message}")


st.divider()
st.markdown("#### 📋 Produktliste")

if not products:
    st.info("ℹ️ Noch keine Produkte vorhanden.")
else:
    for item in products:
        show_product_header(item)

        show_field("Plattform", item["platform"])
        show_field("Partner", item["partner"])
        show_field("Ertragsmodell", item["yield_parameter"])
        show_field("Investmentende", item["termination_parameter"])

        if item["description"]:
            show_field("Beschreibung", item["description"])