import streamlit as st
import pandas as pd
import joblib


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# LOAD MODEL
# ============================================================

model = joblib.load("model/churn_model.pkl")


# ============================================================
# TITLE
# ============================================================

st.title("📊 Customer Churn Prediction")

st.write(
    "Enter customer information below to predict whether "
    "the customer is likely to churn."
)

st.divider()


# ============================================================
# CUSTOMER INPUTS
# ============================================================

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# LEFT COLUMN
# ------------------------------------------------------------

with col1:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

    partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["No", "Yes"]
    )

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=12
    )

    phone_service = st.selectbox(
        "Phone Service",
        ["No", "Yes"]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )


# ------------------------------------------------------------
# RIGHT COLUMN
# ------------------------------------------------------------

with col2:

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    online_security = st.selectbox(
        "Online Security",
        ["No", "Yes", "No internet service"]
    )

    online_backup = st.selectbox(
        "Online Backup",
        ["No", "Yes", "No internet service"]
    )

    device_protection = st.selectbox(
        "Device Protection",
        ["No", "Yes", "No internet service"]
    )

    tech_support = st.selectbox(
        "Tech Support",
        ["No", "Yes", "No internet service"]
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No", "Yes", "No internet service"]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["No", "Yes", "No internet service"]
    )


# ============================================================
# OTHER CUSTOMER INFORMATION
# ============================================================

contract = st.selectbox(
    "Contract",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)


paperless_billing = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)


payment_method = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)


monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)


total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=1000.0
)


# ============================================================
# PREDICTION BUTTON
# ============================================================

if st.button(
    "🔮 Predict Churn",
    use_container_width=True
):

    # ========================================================
    # CONVERT RAW INPUTS INTO MODEL FEATURES
    # ========================================================

    model_input = pd.DataFrame({

        # ----------------------------------------------------
        # Basic numerical / binary features
        # ----------------------------------------------------

        "gender": [
            1 if gender == "Male" else 0
        ],

        "SeniorCitizen": [
            1 if senior_citizen == "Yes" else 0
        ],

        "Partner": [
            1 if partner == "Yes" else 0
        ],

        "Dependents": [
            1 if dependents == "Yes" else 0
        ],

        "tenure": [
            tenure
        ],

        "PhoneService": [
            1 if phone_service == "Yes" else 0
        ],

        "PaperlessBilling": [
            1 if paperless_billing == "Yes" else 0
        ],

        "MonthlyCharges": [
            monthly_charges
        ],

        "TotalCharges": [
            total_charges
        ],


        # ----------------------------------------------------
        # Multiple Lines
        # ----------------------------------------------------

        "MultipleLines_yes": [
            1 if multiple_lines == "Yes" else 0
        ],

        "MultipleLines_no": [
            1 if multiple_lines == "No" else 0
        ],

        "MultipleLines_no_phone": [
            1 if multiple_lines == "No phone service" else 0
        ],


        # ----------------------------------------------------
        # Internet Service
        # ----------------------------------------------------

        "InternetService_DSL": [
            1 if internet_service == "DSL" else 0
        ],

        "InternetService_Fiber_optic": [
            1 if internet_service == "Fiber optic" else 0
        ],

        "InternetService_No": [
            1 if internet_service == "No" else 0
        ],


        # ----------------------------------------------------
        # Online Security
        # ----------------------------------------------------

        "OnlineSecurity_yes": [
            1 if online_security == "Yes" else 0
        ],

        "OnlineSecurity_no": [
            1 if online_security == "No" else 0
        ],

        "OnlineSecurity_no_internet": [
            1 if online_security == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Online Backup
        # ----------------------------------------------------

        "OnlineBackup_yes": [
            1 if online_backup == "Yes" else 0
        ],

        "OnlineBackup_no": [
            1 if online_backup == "No" else 0
        ],

        "OnlineBackup_no_internet": [
            1 if online_backup == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Device Protection
        # ----------------------------------------------------

        "DeviceProtection_yes": [
            1 if device_protection == "Yes" else 0
        ],

        "DeviceProtection_no": [
            1 if device_protection == "No" else 0
        ],

        "DeviceProtection_no_internet": [
            1 if device_protection == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Tech Support
        # ----------------------------------------------------

        "TechSupport_yes": [
            1 if tech_support == "Yes" else 0
        ],

        "TechSupport_no": [
            1 if tech_support == "No" else 0
        ],

        "TechSupport_no_internet": [
            1 if tech_support == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Streaming TV
        # ----------------------------------------------------

        "StreamingTV_yes": [
            1 if streaming_tv == "Yes" else 0
        ],

        "StreamingTV_no": [
            1 if streaming_tv == "No" else 0
        ],

        "StreamingTV_no_internet": [
            1 if streaming_tv == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Streaming Movies
        # ----------------------------------------------------

        "StreamingMovies_yes": [
            1 if streaming_movies == "Yes" else 0
        ],

        "StreamingMovies_no": [
            1 if streaming_movies == "No" else 0
        ],

        "StreamingMovies_no_internet": [
            1 if streaming_movies == "No internet service" else 0
        ],


        # ----------------------------------------------------
        # Contract
        # ----------------------------------------------------

        "Contract_month_to_month": [
            1 if contract == "Month-to-month" else 0
        ],

        "Contract_one_year": [
            1 if contract == "One year" else 0
        ],

        "Contract_two_year": [
            1 if contract == "Two year" else 0
        ],


        # ----------------------------------------------------
        # Payment Method
        # ----------------------------------------------------

        "PaymentMethod_Electronic_check": [
            1 if payment_method == "Electronic check" else 0
        ],

        "PaymentMethod_Mailed_check": [
            1 if payment_method == "Mailed check" else 0
        ],

        "PaymentMethod_Bank_transfer": [
            1 if payment_method == "Bank transfer (automatic)" else 0
        ],

        "PaymentMethod_Credit_card": [
            1 if payment_method == "Credit card (automatic)" else 0
        ]
    })


    # ========================================================
    # ENSURE EXACT FEATURE ORDER
    # ========================================================

    model_input = model_input[
        model.feature_names_in_
    ]


    # ========================================================
    # PREDICTION
    # ========================================================

    prediction = model.predict(model_input)[0]

    probability = model.predict_proba(
        model_input
    )[0][1]


    # ========================================================
    # DISPLAY CUSTOMER INFORMATION
    # ========================================================

    st.divider()

    st.subheader("Customer Information")

    display_data = pd.DataFrame({
        "Feature": [
            "Gender",
            "Senior Citizen",
            "Partner",
            "Dependents",
            "Tenure",
            "Phone Service",
            "Internet Service",
            "Contract",
            "Payment Method",
            "Monthly Charges",
            "Total Charges"
        ],

        "Value": [
            gender,
            senior_citizen,
            partner,
            dependents,
            tenure,
            phone_service,
            internet_service,
            contract,
            payment_method,
            monthly_charges,
            total_charges
        ]
    })

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )


    # ========================================================
    # DISPLAY PREDICTION
    # ========================================================

    st.divider()

    st.subheader("Prediction Result")


    if prediction == 1:

        st.error(
            "⚠️ Customer is likely to CHURN"
        )

    else:

        st.success(
            "✅ Customer is likely to STAY"
        )


    # ========================================================
    # CHURN PROBABILITY
    # ========================================================

    st.metric(
        "Churn Probability",
        f"{probability * 100:.2f}%"
    )


    # ========================================================
    # PROBABILITY INTERPRETATION
    # ========================================================

    if probability >= 0.7:

        st.warning(
            "High churn risk"
        )

    elif probability >= 0.5:

        st.warning(
            "Moderate churn risk"
        )

    else:

        st.info(
            "Low churn risk"
        )