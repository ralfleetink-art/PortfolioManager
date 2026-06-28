import streamlit as st

from services.product_service import (
    create_platform,
    create_partner,
    create_product,
    list_platforms,
    list_partners,
    list_products,
)

st.title("📦 Produkte")

tab1, tab2, tab3 = st.tabs(["Produkte", "Plattformen", "Partner"])

with tab1:
    st.subheader("Neues Produkt")

    platforms = list_platforms()
    partners = list_partners()

    if not platforms:
        st.warning("Bitte zuerst eine Plattform anlegen.")
    else:
        platform_options = {p.name: p.id for p in platforms}
        partner_options = {"Kein Partner": None}
        partner_options.update({p.name: p.id for p in partners})

        with st.form("create_product"):
            name = st.text_input("Produktname")
            platform_name = st.selectbox("Plattform", list(platform_options.keys()))
            partner_name = st.selectbox("Partner", list(partner_options.keys()))
            contract_type = st.selectbox("Vertragsmodell", ["Laufzeit", "Zielwert", "Offen"])
            yield_type = st.selectbox("Renditemodell", ["Festzins", "Performance", "Staking"])
            description = st.text_area("Beschreibung")

            submitted = st.form_submit_button("Produkt speichern")

            if submitted:
                create_product(
                    platform_id=platform_options[platform_name],
                    partner_id=partner_options[partner_name],
                    name=name,
                    contract_type=contract_type,
                    yield_type=yield_type,
                    description=description,
                )
                st.success("Produkt gespeichert.")
                st.rerun()

    st.subheader("Bestehende Produkte")
    products = list_products()

    for product in products:
        partner = product.partner.name if product.partner else "-"
        st.write(
            f"**{product.name}** | {product.platform.name} | {partner} | "
            f"{product.contract_type} | {product.yield_type}"
        )

with tab2:
    st.subheader("Neue Plattform")

    with st.form("create_platform"):
        name = st.text_input("Name")
        website = st.text_input("Website")
        description = st.text_area("Beschreibung")

        submitted = st.form_submit_button("Plattform speichern")

        if submitted:
            create_platform(name=name, website=website, description=description)
            st.success("Plattform gespeichert.")
            st.rerun()

    st.subheader("Bestehende Plattformen")
    for platform in list_platforms():
        st.write(f"**{platform.name}**")

with tab3:
    st.subheader("Neuer Partner")

    platforms = list_platforms()

    if not platforms:
        st.warning("Bitte zuerst eine Plattform anlegen.")
    else:
        platform_options = {p.name: p.id for p in platforms}

        with st.form("create_partner"):
            platform_name = st.selectbox("Plattform", list(platform_options.keys()))
            name = st.text_input("Name")
            contact = st.text_input("Kontakt")
            description = st.text_area("Beschreibung")

            submitted = st.form_submit_button("Partner speichern")

            if submitted:
                create_partner(
                    platform_id=platform_options[platform_name],
                    name=name,
                    contact=contact,
                    description=description,
                )
                st.success("Partner gespeichert.")
                st.rerun()

    st.subheader("Bestehende Partner")
    for partner in list_partners():
        st.write(f"**{partner.name}** | {partner.platform.name}")