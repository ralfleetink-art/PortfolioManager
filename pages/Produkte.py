import streamlit as st

from services.product_service import (
    create_product,
    list_products,
)

st.title("📦 Produkte")

with st.form("product_form"):
    st.subheader("Neues Produkt")

    name = st.text_input("Produktname")
    partner_name = st.text_input("Partner")
    platform_name = st.text_input("Plattform")

    termination_parameter = st.text_input(
        "Beendigungsparameter",
        placeholder="z. B. Zielwert 200 %, Laufzeit 90 Tage, Offen",
    )

    yield_parameter = st.text_input(
        "Ertragsparameter",
        placeholder="z. B. Performance, Festzins, Staking, Copy Trading",
    )

    description = st.text_area("Beschreibung")

    save = st.form_submit_button("Speichern")

    if save:
        if not name.strip():
            st.error("Bitte einen Produktnamen eingeben.")
        elif not termination_parameter.strip():
            st.error("Bitte einen Beendigungsparameter eingeben.")
        elif not yield_parameter.strip():
            st.error("Bitte einen Ertragsparameter eingeben.")
        else:
            success, message = create_product(
                name=name,
                partner_name=partner_name,
                platform_name=platform_name,
                termination_parameter=termination_parameter,
                yield_parameter=yield_parameter,
                description=description,
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

st.divider()

st.subheader("Vorhandene Produkte")

products = list_products()

if not products:
    st.info("Noch keine Produkte vorhanden.")
else:
    for product in products:
        st.markdown(f"### {product['name']}")

        st.write(f"**Partner:** {product['partner']}")
        st.write(f"**Plattform:** {product['platform']}")
        st.write(f"**Beendigungsparameter:** {product['termination_parameter']}")
        st.write(f"**Ertragsparameter:** {product['yield_parameter']}")

        if product["description"]:
            st.caption(product["description"])

        st.divider()