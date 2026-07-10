from datetime import date

import streamlit as st
import streamlit.components.v1 as components

from services.wallet_movement_service import get_wallet_movement
from services.wallet_service import list_wallets
from ui.messages import show_error, show_info, show_success
from ui.sections import show_section
from ui.transfer import (
    get_target_wallets,
    show_transfer_form,
    show_transfer_list,
    show_transfer_summary,
)
from use_cases.transfer import create_transfer, update_transfer


st.caption("💳 Walletbewegungen")
show_section("Walletbewegung")


if "transfer_form_version" not in st.session_state:
    st.session_state["transfer_form_version"] = 0

if "selected_transfer_id" not in st.session_state:
    st.session_state["selected_transfer_id"] = None

if "scroll_to_transfer_form" not in st.session_state:
    st.session_state["scroll_to_transfer_form"] = False

if st.session_state.pop("transfer_saved", False):
    show_success("Walletbewegung wurde gespeichert.")

if st.session_state.pop("transfer_updated", False):
    show_success("Walletbewegung wurde aktualisiert.")


def reset_form():
    st.session_state["transfer_form_version"] += 1
    st.session_state["selected_transfer_id"] = None
    st.session_state["scroll_to_transfer_form"] = False


def list_transfer_wallets():
    return sorted(
        [
            wallet
            for wallet in list_wallets()
            if wallet["active"]
            and wallet["wallet_type"] != "Plattform"
        ],
        key=lambda wallet: wallet["name"],
    )


def get_wallet_by_id(wallets, wallet_id):
    return next(
        (
            wallet
            for wallet in wallets
            if wallet["id"] == wallet_id
        ),
        None,
    )


def wallet_index(wallets, wallet_id):
    if wallet_id is None:
        return None

    for index, wallet in enumerate(wallets):
        if wallet["id"] == wallet_id:
            return index

    return None


token = st.session_state["transfer_form_version"]

wallets = list_transfer_wallets()

if len(wallets) < 2:
    show_info(
        "Für eine Walletbewegung werden mindestens zwei aktive Wallets benötigt."
    )
    st.stop()


selected_transfer = None

if st.session_state["selected_transfer_id"] is not None:
    selected_transfer = get_wallet_movement(
        st.session_state["selected_transfer_id"]
    )

    if not selected_transfer:
        reset_form()
        st.rerun()


edit_key = (
    f"edit_{selected_transfer['id']}"
    if selected_transfer
    else "new"
)


st.markdown(
    '<div id="walletmovement-form"></div>',
    unsafe_allow_html=True,
)

if selected_transfer:
    show_section("✏️ Walletbewegung bearbeiten")
else:
    show_section("➕ Neue Walletbewegung")


if st.session_state.pop("scroll_to_transfer_form", False):
    components.html(
        '''
        <script>
            setTimeout(function () {
                const element =
                    window.parent.document.getElementById(
                        "walletmovement-form"
                    );

                if (element) {
                    element.scrollIntoView({
                        behavior: "smooth",
                        block: "start"
                    });
                }
            }, 250);
        </script>
        ''',
        height=0,
    )


from_wallet_id = (
    selected_transfer["from_wallet_id"]
    if selected_transfer
    else None
)

from_wallet = st.selectbox(
    "Quellwallet",
    options=wallets,
    index=wallet_index(
        wallets,
        from_wallet_id,
    ),
    placeholder="Quellwallet auswählen",
    format_func=lambda wallet: (
        f'{wallet["name"]} · {wallet["asset"]}'
    ),
    key=f"transfer_from_wallet_{token}_{edit_key}",
)


if from_wallet:
    target_wallets = get_target_wallets(
        wallets,
        from_wallet,
    )

    to_wallet = (
        get_wallet_by_id(
            target_wallets,
            selected_transfer["to_wallet_id"],
        )
        if selected_transfer
        else None
    )

    values = {
        "to_wallet_id": (
            selected_transfer["to_wallet_id"]
            if selected_transfer
            else None
        ),
        "amount": (
            float(selected_transfer["amount"])
            if selected_transfer
            else 0.01
        ),
        "booking_date": (
            selected_transfer["date"]
            if selected_transfer
            else date.today()
        ),
        "note": (
            selected_transfer["note"]
            if selected_transfer
            else ""
        ),
    }

    show_transfer_summary(
        from_wallet,
        to_wallet,
    )

    submitted, cancelled, form_values = show_transfer_form(
        from_wallet=from_wallet,
        target_wallets=target_wallets,
        values=values,
        edit_mode=selected_transfer is not None,
        form_key=f"transfer_form_{token}_{edit_key}",
    )

    if cancelled:
        reset_form()
        st.rerun()

    if submitted:
        if selected_transfer:
            success, message = update_transfer(
                movement_id=selected_transfer["id"],
                from_wallet_id=form_values["from_wallet_id"],
                to_wallet_id=form_values["to_wallet_id"],
                amount=form_values["amount"],
                booking_date=form_values["booking_date"],
                note=form_values["note"],
            )

            if success:
                st.session_state["transfer_updated"] = True
                reset_form()
                st.rerun()

            show_error(message)

        else:
            success, message = create_transfer(
                from_wallet_id=form_values["from_wallet_id"],
                to_wallet_id=form_values["to_wallet_id"],
                amount=form_values["amount"],
                booking_date=form_values["booking_date"],
                note=form_values["note"],
            )

            if success:
                st.session_state["transfer_saved"] = True
                reset_form()
                st.rerun()

            show_error(message)


st.divider()

selected_transfer_id = show_transfer_list()

if selected_transfer_id == "RESET":
    reset_form()
    st.rerun()

if selected_transfer_id is not None:
    if (
        st.session_state["selected_transfer_id"]
        != selected_transfer_id
    ):
        st.session_state["selected_transfer_id"] = selected_transfer_id
        st.session_state["transfer_form_version"] += 1
        st.session_state["scroll_to_transfer_form"] = True
        st.rerun()
