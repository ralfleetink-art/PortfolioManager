import streamlit as st


def show_investment_filters(filters):
    st.markdown("#### 🔍 Filter")

    col1, col2, col3 = st.columns(3)

    with col1:
        status = st.selectbox(
            "Status",
            options=["Aktiv", "Alle", "Beendet"],
            key="investment_filter_status",
        )

    with col2:
        platform = st.selectbox(
            "Plattform",
            options=["Alle", *filters["platforms"]],
            key="investment_filter_platform",
        )

    with col3:
        asset = st.selectbox(
            "Asset",
            options=["Alle", *filters["assets"]],
            key="investment_filter_asset",
        )

    return {
        "status": status,
        "platform": platform,
        "asset": asset,
    }