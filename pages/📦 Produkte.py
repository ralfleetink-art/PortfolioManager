import streamlit as st

from services.product_service import (
    create_product,
    get_product,
    list_products,
    update_product,
)


st.caption("📦 Produkte")

if "product_message" in st.session_state:
    st.markdown(
        f"""
        <div style="
            background:#eef7ee;
            border:1px solid #cfe8cf;
            padding:8px 10px;
            margin:6px 0 12px 0;
            border-radius:4px;
            font-size:0.9rem;
        ">
            ✅ {st.session_state.product_message}
        </div>
        """,
        unsafe_allow_html=True,
    )
    del st.session_state.product_message

if "edit_product_id" not in st.session_state:
    st.session_state.edit_product_id = None

if "product_form_version" not in st.session_state:
    st.session_state.product_form_version = 0


def start_edit(product_id):
    st.session_state.edit_product_id = product_id


def cancel_edit():
    st.session_state.edit_product_id = None


def reset_form():
    st.session_state.product_form_version += 1


def show_field(label, value):
    value = value if value else "-"
    st.markdown(
        f"""
        <div style="line-height:1.2; margin:0 0 1px 0; font-size:0.92rem;">
            <span style="display:inline-block; width:150px; color:#666;">{label}</span>
            <span>{value}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_record_header(name, status, product_id):
    st.markdown(
        f"""
        <div style="
            background:#f2f2f2;
            border:1px solid #d8d8d8;
            border-radius:4px;
            padding:6px 10px;
            margin:10px 0 5px 0;
            display:flex;
            align-items:center;
            justify-content:space-between;
            font-size:0.95rem;
        ">
            <div style="font-weight:600;">{name}</div>
            <div style="display:flex; gap:18px; align-items:center;">
                <span>Status: {status}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, _, action_col = st.columns([6, 2, 1.5])
    with action_col:
        if st.button("✏️ Bearbeiten", key=f"edit_product_{product_id}"):
            start_edit(product_id)
            st.rerun()


edit_mode = st.session_state.edit_product_id is not None
product = get_product(st.session_state.edit_product_id) if edit_mode else None

if edit_mode and not product:
    st.error("Das Produkt wurde nicht gefunden.")
    cancel_edit()
    st.rerun()


st.markdown("### Produkt bearbeiten" if edit_mode else "### Produkt anlegen")

form_key = f"product_form_{st.session_state.product_form_version}"

with st.form(form_key):
    name = st.text_input(
        "Wie heißt das Investment?",
        value=product["name"] if product else "",
        placeholder="z. B. Alpha Target 200 %",
    )

    description = st.text_area(
        "Weitere Beschreibung",
        value=product["description"] if product else "",
        placeholder="Optional",
    )

    platform_name = st.text_input(
        "Über welche Plattform läuft das Investment?",
        value=product["platform"] if product else "",
        placeholder="z. B. Bitget",
    )

    partner_name = st.text_input(
        "Wer ist der Partner? (optional)",
        value=product["partner"] if product else "",
        placeholder="z. B. Trader Max",
    )

    yield_parameter = st.text_input(
        "Wie entstehen die Erträge?",
        value=product["yield_parameter"] if product else "",
        placeholder="z. B. Performance, Festzins, Staking",
    )

    termination_parameter = st.text_input(
        "Wie endet das Investment?",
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

    submitted = st.form_submit_button(
        "💾 Änderungen speichern" if edit_mode else "💾 Speichern"
    )

    if submitted:
        if not name.strip():
            st.error("Bitte gib einen Namen ein.")
        elif not platform_name.strip():
            st.error("Bitte gib eine Plattform ein.")
        elif not yield_parameter.strip():
            st.error("Bitte beschreibe, wie die Erträge entstehen.")
        elif not termination_parameter.strip():
            st.error("Bitte beschreibe, wie das Investment endet.")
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
                st.error(message)

if edit_mode:
    if st.button("❌ Abbrechen"):
        cancel_edit()
        reset_form()
        st.rerun()


st.divider()
st.markdown("### Produktliste")

products = list_products()

if not products:
    st.info("Noch keine Produkte vorhanden.")
else:
    for item in products:
        status = "🟢 Aktiv" if item["active"] else "🔴 Inaktiv"

        show_record_header(item["name"], status, item["id"])

        show_field("Plattform", item["platform"])
        show_field("Partner", item["partner"])
        show_field("Ertragsmodell", item["yield_parameter"])
        show_field("Investmentende", item["termination_parameter"])

        if item["description"]:
            show_field("Beschreibung", item["description"])