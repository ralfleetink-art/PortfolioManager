import streamlit as st


def show_investment_filters(filters):
    st.markdown("###### 🔍 Filter")

    status_options = [
        f'Alle ({filters["status"]["Alle"]})',
        f'Aktiv ({filters["status"]["Aktiv"]})',
        f'Beendet ({filters["status"]["Beendet"]})',
    ]

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_status = st.selectbox(
            "Status",
            options=status_options,
            index=1,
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
        "status": selected_status.split(" (")[0],
        "platform": platform,
        "asset": asset,
    }