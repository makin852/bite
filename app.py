import streamlit as st
import pandas as pd
import os
from datetime import date
from plyer import notification

st.set_page_config(
    page_title="SmartBite",
    page_icon="🍽️",
    layout="wide"
)

st.sidebar.title("🍽️ SmartBite")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Ingredients",
        "Recipes",
        "Expiry Alerts",
        "Meal Reminders"
    ]
)

if menu == "Dashboard":
    st.title("📊 Dashboard")
    st.write("Welcome to SmartBite")

elif menu == "Ingredients":

    st.title("🥕 Ingredient Manager")

    columns = [
        "Ingredient",
        "Quantity",
        "Expiry"
    ]

    if not os.path.exists(
        "ingredients.csv"
    ):

        pd.DataFrame(
            columns=columns
        ).to_csv(
            "ingredients.csv",
            index=False
        )

    ingredient = st.text_input(
        "Ingredient Name"
    )

    quantity = st.text_input(
        "Quantity"
    )

    expiry = st.date_input(
        "Expiry Date"
    )

    if st.button(
        "Add Ingredient"
    ):

        df = pd.read_csv(
            "ingredients.csv"
        )

        df.loc[len(df)] = [
            ingredient,
            quantity,
            expiry
        ]

        df.to_csv(
            "ingredients.csv",
            index=False
        )

        st.success(
            "Ingredient Added!"
        )

        st.rerun()

    st.subheader(
        "Stored Ingredients"
    )

    df = pd.read_csv(
        "ingredients.csv"
    )

    if len(df) > 0:

        st.dataframe(
            df,
            use_container_width=True
        )

        ingredient_to_delete = st.selectbox(
            "Select Ingredient To Delete",
            df["Ingredient"]
        )

        if st.button(
            "Delete Ingredient"
        ):

            df = df[
                df["Ingredient"]
                != ingredient_to_delete
            ]

            df.to_csv(
                "ingredients.csv",
                index=False
            )

            st.success(
                "Ingredient Deleted!"
            )

            st.rerun()

    else:

        st.info(
            "No ingredients added yet."
        )

elif menu == "Expiry Alerts":

    st.title("⚠️ Expiry Alerts")

    from plyer import notification

    if not os.path.exists(
        "ingredients.csv"
    ):

        st.warning(
            "No ingredients found."
        )

    else:

        df = pd.read_csv(
            "ingredients.csv"
        )

        if len(df) == 0:

            st.info(
                "No ingredients added."
            )

        else:

            today = date.today()

            expired_count = 0
            soon_count = 0

            for _, row in df.iterrows():

                expiry_date = pd.to_datetime(
                    row["Expiry"]
                ).date()

                days_left = (
                    expiry_date - today
                ).days

                if days_left < 0:

                    st.error(
                        f"❌ {row['Ingredient']} has expired!"
                    )

                    notification.notify(
                        title="❌ SmartBite Alert",
                        message=f"{row['Ingredient']} has expired!",
                        timeout=10
                    )

                    expired_count += 1

                elif days_left == 0:

                    st.warning(
                        f"⚠️ {row['Ingredient']} expires today!"
                    )

                    notification.notify(
                        title="⚠️ SmartBite Alert",
                        message=f"{row['Ingredient']} expires today!",
                        timeout=10
                    )

                    soon_count += 1

                elif days_left == 1:

                    st.warning(
                        f"⚠️ {row['Ingredient']} expires tomorrow!"
                    )

                    notification.notify(
                        title="⚠️ SmartBite Alert",
                        message=f"{row['Ingredient']} expires tomorrow!",
                        timeout=10
                    )

                    soon_count += 1

                elif days_left <= 2:

                    st.warning(
                        f"⚠️ {row['Ingredient']} expires in {days_left} day(s)"
                    )

                    soon_count += 1

            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Expired Items",
                    expired_count
                )

            with col2:

                st.metric(
                    "Expiring Soon",
                    soon_count
                )

elif menu == "Recipes":
    st.title("🍳 Recipes")

elif menu == "Meal Reminders":
    st.title("⏰ Meal Reminders")