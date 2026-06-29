import streamlit as st

from services.product_service import (
    create_product,
    get_product,
    list_products,
    update_product,
)


st.title("📦 Produkte")


if "edit_product_id" not in st.session_state:
    st.session_state.edit_product_id = None


def start_edit(product_id):
    st.session_state.edit_product_id = product_id


def cancel_edit():
    st.session_state.edit_product_id = None


edit_mode = st.session_state.edit_product_id is not None
product = get_product(st.session_state.edit_product_id) if edit_mode else None

if edit_mode and not product:
    st.error("Das Produkt wurde nicht gefunden.")
    cancel_edit()
    st.rerun()


st.subheader("Produkt bearbeiten" if edit_mode else "Neues Produkt")

with st.form("product_form"):
    st.markdown("### Allgemein")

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

    st.markdown("### Anbieter")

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

    st.markdown("### Funktionsweise")

    yield_parameter = st.text_input(
        "Wie entstehen die Erträge?",
        value=product["yield_parameter"] if product else "",
        placeholder="z. B. Performance, Festzins, Staking, Copy Trading",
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
        "Änderungen speichern" if edit_mode else "Produkt speichern"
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
                st.success(message)
                cancel_edit()
                st.rerun()
            else:
                st.error(message)

if edit_mode:
    if st.button("Bearbeiten abbrechen"):
        cancel_edit()
        st.rerun()


st.divider()
st.subheader("Vorhandene Produkte")

products = list_products()

if not products:
    st.info("Noch keine Produkte vorhanden.")
else:
    for item in products:
        status = "Aktiv" if item["active"] else "Inaktiv"

        with st.container(border=True):
            st.markdown(f"### 📦 {item['name']}")

            st.write(f"**Erträge:** {item['yield_parameter']}")
            st.write(f"**Ende:** {item['termination_parameter']}")
            st.write(f"**Plattform:** {item['platform']}")
            st.write(f"**Partner:** {item['partner'] if item['partner'] else '-'}")
            st.write(f"**Status:** {status}")

            if item["description"]:
                st.caption(item["description"])

            if st.button("Bearbeiten", key=f"edit_{item['id']}"):
                start_edit(item["id"])
                st.rerun()