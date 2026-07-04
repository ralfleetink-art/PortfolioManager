import streamlit as st


def show_summary_card(title, rows):
    with st.container(border=True):
        st.markdown(f"**{title}**")

        for label, value in rows:
            col1, col2 = st.columns([1, 3])

            with col1:
                st.caption(str(label))

            with col2:
                st.write(value if value else "-")