import streamlit as st


def show_success(text):
    st.success(f"✅ {text}")


def show_info(text):
    st.info(f"ℹ️ {text}")


def show_error(text):
    st.error(f"⚠️ {text}")