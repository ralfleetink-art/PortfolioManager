import streamlit as st
from html import escape

from services.contract_service import list_contracts


st.caption("📄 Investments")
st.markdown("#### 📋 Investmentliste")


def format_date(value):
    if not value:
        return "-"

    return value.strftime("%d.%m.%Y")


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


def show_investment_header(item):
    if item["status"] == "Aktiv":
        status = "🟢 Aktiv"
    elif item["status"] == "Beendet":
        status = "🔴 Beendet"
    else:
        status = f"⚪ {escape(item['status'])}"

    number = escape(item["number"])
    product = escape(item["product"])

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
            <div>
                <span style="font-weight:600;">{number}</span>
                <span style="margin-left:10px;">{product}</span>
            </div>
            <div>{status}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


contracts = list_contracts()

if not contracts:
    st.info("ℹ️ Noch keine Investments vorhanden.")
else:
    for item in contracts:
        show_investment_header(item)

        show_field("Produkt", item["product"])
        show_field("Asset", item["asset"])
        show_field("Startdatum", format_date(item["start_date"]))
        show_field("Enddatum", format_date(item["end_date"]))

        if item["note"]:
            show_field("Bemerkung", item["note"])