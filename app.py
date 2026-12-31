
import json
import pickle

import numpy as np
import pandas as pd
import requests
import streamlit as st
import tensorflow as tf

from PIL import Image

from farming_chatbot import farming_chatbot

from database import (
    save_prediction,
    get_history,
    add_farm_record,
    get_farm_records,
    update_farm_record,
    delete_farm_record,
    add_finance_record,
    get_finance_records
)


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)
# ==========================================
# NATURE STARTUP LOADING SCREEN
# ==========================================

import time

if "startup_completed" not in st.session_state:

    loading_screen = st.empty()

    with loading_screen.container():

        st.markdown("""
        <style>
        .nature-screen {
            position: fixed;
            inset: 0;
            z-index: 999999;
            background:
                linear-gradient(rgba(0,35,15,0.55),
                                rgba(0,35,15,0.75)),
                url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1920");
            background-size: cover;
            background-position: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: white;
            font-family: Arial, sans-serif;
        }

        .nature-title {
            font-size: 42px;
            font-weight: 800;
            letter-spacing: 2px;
        }

        .nature-subtitle {
            font-size: 17px;
            margin-top: 12px;
        }

        .nature-loader {
            width: 280px;
            height: 7px;
            background: rgba(255,255,255,0.3);
            border-radius: 20px;
            margin-top: 35px;
            overflow: hidden;
        }

        .nature-progress {
            width: 0%;
            height: 100%;
            background: #8cff78;
            animation: loading 3s linear forwards;
        }

        @keyframes loading {
            from { width: 0%; }
            to { width: 100%; }
        }
        </style>

        <div class="nature-screen">
            <div style="font-size:65px;">🌱</div>
            <div class="nature-title">
                AI SMART FARMING
            </div>
            <div class="nature-subtitle">
                Intelligent Agriculture Assistant
            </div>
            <div class="nature-loader">
                <div class="nature-progress"></div>
            </div>
            <div style="margin-top:18px;">
                Preparing your smart farming experience...
            </div>
        </div>
        """, unsafe_allow_html=True)

    time.sleep(3)

    loading_screen.empty()
    st.session_state["startup_completed"] = True

# =========================================================

# =========================================================
# 2. PROFESSIONAL GREEN DASHBOARD DESIGN
# =========================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background: #f5f8f6;
    color: #1c3327;
    font-family: "Segoe UI", sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #103d2b, #176b43, #208653);
    border-right: 1px solid rgba(255,255,255,0.1);
}

[data-testid="stSidebar"] > div {
    padding-top: 25px;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label {
    padding: 10px 12px;
    border-radius: 9px;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label:hover {
    background: rgba(255,255,255,0.13);
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #174f32 !important;
}

/* MAIN TITLE */

.main-title {
    color: #145c37;
    font-size: clamp(1.7rem, 3vw, 2.5rem);
    font-weight: 850;
    letter-spacing: -1px;
    margin-bottom: 0;
}

.subtitle {
    color: #718477;
    font-size: 1rem;
    margin-top: 7px;
    margin-bottom: 25px;
}

/* HERO SECTION */

.hero {
    background: linear-gradient(115deg, #103f2b 0%, #16834a 55%, #35a96b 100%);
    padding: 32px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(22, 131, 74, 0.15);
}

.hero h2 {
    color: white !important;
    font-size: 1.9rem;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #e5f7eb !important;
    font-size: 1.05rem;
    margin-bottom: 0;
}

/* HEADINGS */

h1, h2, h3 {
    color: #174c32;
    font-weight: 750;
}

h4 {
    color: #28754a;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e3eee6;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(20, 80, 45, 0.05);
    transition: 0.2s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: #80bd96;
    box-shadow: 0 7px 20px rgba(20, 80, 45, 0.10);
    transform: translateY(-2px);
}

[data-testid="stMetricLabel"] {
    color: #6b8172;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #145c37;
    font-weight: 800;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    font-size: clamp(1.1rem, 1.7vw, 1.9rem) !important;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(110deg, #16834a, #239b5c);
    color: white !important;
    border: none;
    border-radius: 10px;
    min-height: 42px;
    font-weight: 650;
    transition: all 0.2s ease;
    box-shadow: 0 3px 10px rgba(22, 131, 74, 0.12);
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #105c36;
    border: none;
    color: white !important;
    transform: translateY(-1px);
}

/* INPUT FIELDS */

[data-baseweb="input"],
[data-baseweb="textarea"],
[data-baseweb="select"] {
    border-radius: 9px;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea {
    border-radius: 9px;
}

/* FORMS AND TABS */

[data-testid="stForm"] {
    background: #ffffff;
    padding: 22px;
    border: 1px solid #e3eee6;
    border-radius: 16px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 1px solid #dce9df;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 9px 9px 0 0;
    padding: 12px 17px;
    font-weight: 650;
}

.stTabs [aria-selected="true"] {
    color: #16834a !important;
    border-bottom-color: #16834a !important;
}

/* DATA TABLES */

[data-testid="stDataFrame"] {
    background: #ffffff;
    border: 1px solid #e3eee6;
    border-radius: 13px;
    overflow: hidden;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* CHAT */

[data-testid="stChatMessage"] {
    border-radius: 13px;
    border: 1px solid #e3eee6;
    padding: 12px;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #8ab99a;
    border-radius: 14px;
    padding: 12px;
}

/* DIVIDERS */

hr {
    border-color: #e1ebe4;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* FOOTER */

footer {
    visibility: hidden;
}

/* RESPONSIVE DESIGN */

@media (max-width: 768px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 22px;
    }

    .hero h2 {
        font-size: 1.5rem;
    }

    .main-title {
        font-size: 1.7rem;
    }
}

</style>
""", unsafe_allow_html=True)



# =========================================================
# 3. DISEASE GUIDANCE
# =========================================================

def get_disease_guidance(disease_name):

    guides = {

        "Pepper__bell___Bacterial_spot": {
            "status": "Bacterial spot",
            "actions": [
                "Remove badly affected leaves and plant debris.",
                "Avoid overhead irrigation.",
                "Use clean seeds and disease-free seedlings.",
                "Rotate away from pepper and tomato."
            ],
            "prevention": "Maintain plant spacing, sanitize tools and avoid handling wet plants."
        },

        "Tomato_Bacterial_spot": {
            "status": "Bacterial spot",
            "actions": [
                "Remove badly affected leaves.",
                "Avoid overhead watering.",
                "Use healthy seedlings.",
                "Rotate crops."
            ],
            "prevention": "Keep foliage dry, improve airflow and sanitize tools."
        },

        "Potato___Early_blight": {
            "status": "Early blight",
            "actions": [
                "Remove infected lower leaves.",
                "Remove crop debris.",
                "Maintain balanced crop nutrition.",
                "Practice crop rotation."
            ],
            "prevention": "Use healthy seed tubers and avoid prolonged leaf wetness."
        },

        "Potato___Late_blight": {
            "status": "Late blight",
            "actions": [
                "Safely dispose of infected plants and tubers.",
                "Avoid overhead irrigation.",
                "Monitor crops during cool and wet weather.",
                "Seek prompt local agricultural advice."
            ],
            "prevention": "Use healthy certified seed, good drainage and regular crop inspection."
        },

        "Tomato_Early_blight": {
            "status": "Early blight",
            "actions": [
                "Remove infected lower leaves.",
                "Remove crop debris.",
                "Avoid water stress.",
                "Practice crop rotation."
            ],
            "prevention": "Use healthy seedlings, mulch and maintain proper plant spacing."
        },

        "Tomato_Late_blight": {
            "status": "Late blight",
            "actions": [
                "Remove infected plant material safely.",
                "Avoid overhead irrigation.",
                "Inspect nearby plants.",
                "Seek prompt local agricultural advice."
            ],
            "prevention": "Maintain airflow and drainage, especially during cool, wet weather."
        },

        "Tomato_Leaf_Mold": {
            "status": "Leaf mold",
            "actions": [
                "Remove severely affected leaves.",
                "Reduce humidity around plants.",
                "Avoid wetting foliage.",
                "Improve greenhouse ventilation."
            ],
            "prevention": "Provide adequate spacing, airflow and crop sanitation."
        },

        "Tomato_Septoria_leaf_spot": {
            "status": "Septoria leaf spot",
            "actions": [
                "Remove infected lower leaves.",
                "Avoid overhead watering.",
                "Remove crop debris.",
                "Practice crop rotation."
            ],
            "prevention": "Use mulch, adequate spacing and disease-free seedlings."
        },

        "Tomato_Spider_mites_Two_spotted_spider_mite": {
            "status": "Two-spotted spider mites",
            "actions": [
                "Check undersides of leaves for mites and webbing.",
                "Remove badly infested leaves where practical.",
                "Manage dust and plant stress.",
                "Encourage natural predators."
            ],
            "prevention": "Scout regularly, control weeds and avoid unnecessary broad-spectrum insecticides."
        },

        "Tomato__Target_Spot": {
            "status": "Target spot",
            "actions": [
                "Remove heavily affected leaves.",
                "Remove crop debris.",
                "Avoid overhead irrigation.",
                "Improve airflow."
            ],
            "prevention": "Use healthy seedlings, maintain spacing and sanitize tools."
        },

        "Tomato__Tomato_YellowLeaf__Curl_Virus": {
            "status": "Tomato yellow leaf curl virus",
            "actions": [
                "There is no curative treatment for an infected plant.",
                "Remove severely affected plants to reduce spread.",
                "Inspect plants for whiteflies.",
                "Follow local integrated whitefly management advice."
            ],
            "prevention": "Use resistant varieties where available, healthy seedlings and regular whitefly monitoring."
        },

        "Tomato__Tomato_mosaic_virus": {
            "status": "Tomato mosaic virus",
            "actions": [
                "There is no curative treatment.",
                "Remove infected plants carefully.",
                "Wash hands and disinfect tools.",
                "Avoid cross-contamination between plants."
            ],
            "prevention": "Use virus-free seeds, clean tools and control weeds."
        },

        "Pepper__bell___healthy": {
            "status": "Healthy pepper leaf",
            "actions": [
                "No disease symptoms were identified by this model.",
                "Continue regular crop inspection."
            ],
            "prevention": "Maintain proper spacing, irrigation and crop sanitation."
        },

        "Potato___healthy": {
            "status": "Healthy potato leaf",
            "actions": [
                "No disease symptoms were identified by this model.",
                "Continue regular crop inspection."
            ],
            "prevention": "Use healthy seed tubers, rotate crops and maintain drainage."
        },

        "Tomato_healthy": {
            "status": "Healthy tomato leaf",
            "actions": [
                "No disease symptoms were identified by this model.",
                "Continue checking for leaf spots, curling and pests."
            ],
            "prevention": "Maintain proper spacing, irrigation and crop sanitation."
        }
    }

    return guides.get(disease_name, {
        "status": "Guidance not available",
        "actions": [
            "The model label does not have a mapped management guide."
        ],
        "prevention": "Consult a local agricultural officer or plant pathologist."
    })


# =========================================================
# 4. LOAD MODELS
# =========================================================

@st.cache_resource
def load_disease_model():

    return tf.keras.models.load_model(
        "models/plant_disease_model.keras"
    )


@st.cache_data
def load_class_names():

    with open(
        "models/class_names.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


@st.cache_resource
def load_crop_model():

    with open(
        "models/crop_recommendation_model.pkl",
        "rb"
    ) as file:

        return pickle.load(file)


try:

    disease_model = load_disease_model()
    class_names = load_class_names()

except Exception as error:

    st.error(
        f"Could not load the disease model or class names: {error}"
    )

    st.stop()


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

page_options = [
    "Overview",
    "Disease Detection",
    "Crop Recommendation",
    "Fertilizer Guide",
    "Weather",
    "Farming Chatbot",
    "Farmer Dashboard",
    "Farm Management"
]

if "selected_page" not in st.session_state:

    st.session_state["selected_page"] = "Overview"


with st.sidebar:

    st.markdown("## 🌱 Smart Farming")

    st.caption("AI-powered farmer assistant")

    page = st.radio(
        "NAVIGATION",
        page_options,
        key="selected_page"
    )

    st.divider()

    language = st.selectbox(
        "🌐 Language / भाषा",
        ["English", "मराठी"]
    )

    st.caption("AI Smart Farming Assistant")


# =========================================================
# 6. APPLICATION HEADER
# =========================================================

st.markdown(
    '<div class="main-title">🌱 AI Smart Farming Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart tools for healthier crops and better farming decisions.</div>',
    unsafe_allow_html=True
)


# =========================================================

# =========================================================
# 7. PROFESSIONAL OVERVIEW DASHBOARD
# =========================================================

if page == "Overview":

    # Welcome banner
    st.markdown("""
    <div class="hero">
        <h2>Welcome to Smart Farming! 🌱</h2>
        <p>
            Your intelligent farming companion.
            Monitor crops, detect diseases and make smarter decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Dashboard statistics
    st.subheader("📊 Project Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="🤖 AI Models",
            value="2",
            help="Disease detection and crop recommendation models"
        )

    with col2:
        st.metric(
            label="🔬 Disease Classes",
            value="15"
        )

    with col3:
        st.metric(
            label="🌾 Crop Dataset",
            value="2,200"
        )

    with col4:
        st.metric(
            label="🌐 Languages",
            value="2"
        )

    st.divider()

    # Main features
    st.subheader("🚀 Smart Farming Services")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:16px;
            border:1px solid #dcebe0;
            min-height:175px;
        ">
            <h2>🔬 Disease Detection</h2>
            <p style="color:#607568;">
                Upload a plant leaf image and let AI identify
                possible plant diseases.
            </p>
            <b style="color:#16834a;">AI-powered image analysis</b>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Disease Detection →",
            key="overview_disease",
            use_container_width=True
        ):
            st.session_state["selected_page"] = "Disease Detection"
            st.rerun()

    with col2:

        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:16px;
            border:1px solid #dcebe0;
            min-height:175px;
        ">
            <h2>🌾 Crop Recommendation</h2>
            <p style="color:#607568;">
                Enter soil and weather information to receive
                a machine-learning crop suggestion.
            </p>
            <b style="color:#16834a;">Smart crop suggestions</b>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Crop Recommendation →",
            key="overview_crop",
            use_container_width=True
        ):
            st.session_state["selected_page"] = "Crop Recommendation"
            st.rerun()

    st.write("")

    col3, col4 = st.columns(2)

    with col3:

        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:16px;
            border:1px solid #dcebe0;
            min-height:175px;
        ">
            <h2>🌦️ Weather Forecast</h2>
            <p style="color:#607568;">
                View current weather conditions and a
                seven-day weather forecast.
            </p>
            <b style="color:#16834a;">Live weather information</b>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Weather →",
            key="overview_weather",
            use_container_width=True
        ):
            st.session_state["selected_page"] = "Weather"
            st.rerun()

    with col4:

        st.markdown("""
        <div style="
            background:white;
            padding:22px;
            border-radius:16px;
            border:1px solid #dcebe0;
            min-height:175px;
        ">
            <h2>🚜 Farm Management</h2>
            <p style="color:#607568;">
                Maintain farm records and track income
                and expenses in one place.
            </p>
            <b style="color:#16834a;">Complete farm management</b>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Farm Management →",
            key="overview_farm",
            use_container_width=True
        ):
            st.session_state["selected_page"] = "Farm Management"
            st.rerun()

    st.divider()

    # Additional services
    st.subheader("🛠️ Additional Tools")

    tool1, tool2, tool3 = st.columns(3)

    with tool1:
        st.markdown("### 🌿 Fertilizer Guide")
        st.caption("Check basic soil nutrient status.")

        if st.button("Open Fertilizer Guide", use_container_width=True):
            st.session_state["selected_page"] = "Fertilizer Guide"
            st.rerun()

    with tool2:
        st.markdown("### 🤖 Farming Chatbot")
        st.caption("Ask basic farming questions.")

        if st.button("Open Farming Chatbot", use_container_width=True):
            st.session_state["selected_page"] = "Farming Chatbot"
            st.rerun()

    with tool3:
        st.markdown("### 📊 Farmer Dashboard")
        st.caption("Review prediction history and analytics.")

        if st.button("Open Farmer Dashboard", use_container_width=True):
            st.session_state["selected_page"] = "Farmer Dashboard"
            st.rerun()

    st.divider()

    st.info(
        "Note: AI recommendations are educational suggestions. "
        "Verify crop, disease and fertilizer decisions using "
        "local agricultural expertise and soil testing."
    )



# =========================================================
# 8. DISEASE DETECTION PAGE
# =========================================================

elif page == "Disease Detection":

    st.header("🔬 Plant Disease Detection")

    st.write(
        "Upload a clear image of a plant leaf to identify its possible disease."
    )

    uploaded_file = st.file_uploader(
        "Upload Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        col1, col2 = st.columns(2)

        with col1:

            st.image(
                image,
                caption="Uploaded Leaf Image",
                use_container_width=True
            )

        with col2:

            st.markdown("### Image Information")

            st.write(f"Image size: {image.size}")

            st.write(f"Image format: {uploaded_file.type}")

            if st.button(
                "🔍 Detect Disease",
                use_container_width=True
            ):

                with st.spinner("Analyzing leaf image..."):

                    try:

                        resized_image = image.resize((128, 128))

                        image_array = np.array(
                            resized_image,
                            dtype=np.float32
                        )

                        image_array = np.expand_dims(
                            image_array,
                            axis=0
                        )

                        predictions = disease_model.predict(
                            image_array,
                            verbose=0
                        )

                        predicted_index = int(
                            np.argmax(predictions[0])
                        )

                        predicted_disease = class_names[
                            predicted_index
                        ]

                        confidence = float(
                            predictions[0][predicted_index] * 100
                        )

                        guidance = get_disease_guidance(
                            predicted_disease
                        )

                        st.session_state["disease_result"] = {
                            "disease": predicted_disease,
                            "confidence": confidence,
                            "guidance": guidance
                        }

                        save_prediction(
                            "Disease Detection",
                            predicted_disease,
                            confidence
                        )

                    except Exception as error:

                        st.error(
                            f"Prediction failed: {error}"
                        )

    if "disease_result" in st.session_state:

        result = st.session_state["disease_result"]

        st.divider()

        st.subheader("🔬 Prediction Result")

        st.success(
            f"Predicted Category: {result['disease']}"
        )

        st.metric(
            "AI Confidence",
            f"{result['confidence']:.2f}%"
        )

        if result["confidence"] >= 85:

            st.info(
                "High model confidence. Verify the result using actual field symptoms."
            )

        else:

            st.warning(
                "The model is uncertain. Try a clearer image and verify the result manually."
            )

        st.caption(
            "Model confidence is not proof of a confirmed disease."
        )

        guidance = result["guidance"]

        st.subheader("🩺 Disease Management Guide")

        st.markdown(
            f"**Detected category:** {guidance['status']}"
        )

        st.markdown("**Recommended management steps:**")

        for action in guidance["actions"]:

            st.write(f"• {action}")

        st.markdown("**Prevention:**")

        st.write(guidance["prevention"])

        st.warning(
            "For pesticide or fungicide selection, follow the product label "
            "and advice from a qualified local agricultural expert."
        )


# =========================================================
# 9. CROP RECOMMENDATION PAGE
# =========================================================

elif page == "Crop Recommendation":

    st.header("🌾 AI Crop Recommendation")

    st.write(
        "Enter soil nutrient and weather values to get a crop suggestion."
    )

    with st.form("crop_recommendation_form"):

        col1, col2, col3 = st.columns(3)

        with col1:

            nitrogen = st.number_input(
                "Nitrogen (N)",
                min_value=0.0,
                max_value=200.0,
                value=90.0
            )

            phosphorus = st.number_input(
                "Phosphorus (P)",
                min_value=0.0,
                max_value=200.0,
                value=42.0
            )

            potassium = st.number_input(
                "Potassium (K)",
                min_value=0.0,
                max_value=250.0,
                value=43.0
            )

        with col2:

            temperature = st.number_input(
                "Temperature (°C)",
                min_value=0.0,
                max_value=60.0,
                value=25.0
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=80.0
            )

        with col3:

            ph = st.number_input(
                "Soil pH",
                min_value=0.0,
                max_value=14.0,
                value=6.5
            )

            rainfall = st.number_input(
                "Rainfall (mm)",
                min_value=0.0,
                max_value=5000.0,
                value=200.0
            )

        submitted = st.form_submit_button(
            "🌱 Recommend Crop",
            use_container_width=True
        )

    if submitted:

        try:

            crop_model = load_crop_model()

            input_data = pd.DataFrame(
                [[
                    nitrogen,
                    phosphorus,
                    potassium,
                    temperature,
                    humidity,
                    ph,
                    rainfall
                ]],
                columns=[
                    "N",
                    "P",
                    "K",
                    "temperature",
                    "humidity",
                    "ph",
                    "rainfall"
                ]
            )

            prediction = crop_model.predict(input_data)

            recommended_crop = str(prediction[0])

            st.session_state["crop_result"] = recommended_crop

            save_prediction(
                "Crop Recommendation",
                recommended_crop,
                0
            )

        except Exception as error:

            st.error(
                f"Crop recommendation failed: {error}"
            )

    if "crop_result" in st.session_state:

        st.divider()

        st.subheader("🌱 Recommendation Result")

        st.success(
            f"Recommended Crop: {st.session_state['crop_result'].title()}"
        )

        st.info(
            "This recommendation is based on the model's training dataset. "
            "Check local soil conditions, water availability, season and market demand before planting."
        )


# =========================================================
# 10. FERTILIZER GUIDE
# =========================================================

elif page == "Fertilizer Guide":

    st.header("🌿 Smart Fertilizer Guide")

    st.write(
        "Enter soil nutrient values to view a basic nutrient status."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            value=30.0,
            key="fert_n"
        )

    with col2:

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            value=20.0,
            key="fert_p"
        )

    with col3:

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            value=20.0,
            key="fert_k"
        )

    if st.button("Check Nutrient Status"):

        st.subheader("Nutrient Status")

        nutrient_data = {
            "Nitrogen": nitrogen,
            "Phosphorus": phosphorus,
            "Potassium": potassium
        }

        for nutrient, value in nutrient_data.items():

            if value < 30:

                st.warning(
                    f"{nutrient}: Low relative to the demo threshold."
                )

            elif value < 60:

                st.info(
                    f"{nutrient}: Moderate relative to the demo threshold."
                )

            else:

                st.success(
                    f"{nutrient}: Higher relative to the demo threshold."
                )

        st.warning(
            "These are demonstration thresholds, not scientific fertilizer recommendations. "
            "Actual nutrient requirements depend on crop, soil test, units and local conditions. "
            "Get a soil test before applying fertilizer."
        )


# =========================================================
# 11. WEATHER PAGE
# =========================================================

elif page == "Weather":

    st.header("🌦️ Live Weather Information")

    st.write(
        "Check current weather and a 7-day forecast using Open-Meteo."
    )

    city = st.text_input(
        "Enter City or Village",
        value="Parli"
    )

    if st.button(
        "🌤️ Get Weather",
        use_container_width=True
    ):

        if not city.strip():

            st.warning("Please enter a city or village name.")

        else:

            try:

                with st.spinner("Fetching weather information..."):

                    geo_url = (
                        "https://geocoding-api.open-meteo.com/v1/search"
                    )

                    geo_response = requests.get(
                        geo_url,
                        params={
                            "name": city.strip(),
                            "count": 1,
                            "language": "en",
                            "format": "json"
                        },
                        timeout=20
                    )

                    geo_response.raise_for_status()

                    geo_data = geo_response.json()

                    locations = geo_data.get("results", [])

                    if not locations:

                        st.error(
                            "Location not found. Check the spelling and try again."
                        )

                    else:

                        location = locations[0]

                        latitude = location["latitude"]
                        longitude = location["longitude"]

                        weather_url = (
                            "https://api.open-meteo.com/v1/forecast"
                        )

                        weather_response = requests.get(
                            weather_url,
                            params={
                                "latitude": latitude,
                                "longitude": longitude,
                                "current": (
                                    "temperature_2m,"
                                    "relative_humidity_2m,"
                                    "apparent_temperature,"
                                    "precipitation,"
                                    "wind_speed_10m"
                                ),
                                "daily": (
                                    "temperature_2m_max,"
                                    "temperature_2m_min,"
                                    "precipitation_probability_max"
                                ),
                                "timezone": "auto",
                                "forecast_days": 7
                            },
                            timeout=20
                        )

                        weather_response.raise_for_status()

                        weather_data = weather_response.json()

                        current = weather_data["current"]

                        st.session_state["weather_data"] = {
                            "location": location,
                            "current": current,
                            "daily": weather_data["daily"]
                        }

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Weather service connection failed: {error}"
                )

            except Exception as error:

                st.error(
                    f"Could not process weather information: {error}"
                )

    if "weather_data" in st.session_state:

        weather = st.session_state["weather_data"]

        location = weather["location"]

        current = weather["current"]

        daily = weather["daily"]

        st.divider()

        st.subheader(
            f"📍 {location.get('name', city)}, "
            f"{location.get('admin1', '')}"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Temperature",
            f"{current['temperature_2m']} °C"
        )

        col2.metric(
            "Feels Like",
            f"{current['apparent_temperature']} °C"
        )

        col3.metric(
            "Humidity",
            f"{current['relative_humidity_2m']}%"
        )

        col4.metric(
            "Wind Speed",
            f"{current['wind_speed_10m']} km/h"
        )

        st.subheader("📅 7-Day Weather Forecast")

        forecast_df = pd.DataFrame({
            "Date": daily["time"],
            "Maximum Temperature (°C)": daily["temperature_2m_max"],
            "Minimum Temperature (°C)": daily["temperature_2m_min"],
            "Rain Probability (%)": daily["precipitation_probability_max"]
        })

        st.dataframe(
            forecast_df,
            use_container_width=True,
            hide_index=True
        )

        st.line_chart(
            forecast_df.set_index("Date")[
                [
                    "Maximum Temperature (°C)",
                    "Minimum Temperature (°C)"
                ]
            ]
        )

        st.caption(
            "Weather information is supplied by Open-Meteo. Forecasts can change."
        )


# =========================================================
# 12. FARMING CHATBOT
# =========================================================

elif page == "Farming Chatbot":

    st.header("🤖 Farming Assistant Chatbot")

    st.write(
        "Ask basic questions about crops, irrigation, fertilizers and farming."
    )

    if "chat_messages" not in st.session_state:

        st.session_state["chat_messages"] = []

    for message in st.session_state["chat_messages"]:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask your farming question..."
    )

    if user_question:

        st.session_state["chat_messages"].append({
            "role": "user",
            "content": user_question
        })

        try:

            answer = farming_chatbot(user_question)

            if not answer:

                answer = (
                    "Sorry, I could not find an answer. "
                    "Try asking another farming question."
                )

        except Exception as error:

            answer = f"Chatbot error: {error}"

        st.session_state["chat_messages"].append({
            "role": "assistant",
            "content": str(answer)
        })

        st.rerun()

    if st.button("🗑️ Clear Chat"):

        st.session_state["chat_messages"] = []

        st.rerun()


# =========================================================
# 13. FARMER DASHBOARD
# =========================================================

elif page == "Farmer Dashboard":

    st.header("📊 Farmer Analytics Dashboard")

    st.write(
        "Monitor your AI predictions, view statistics and download prediction history."
    )

    try:

        history = get_history()

        if history:

            df = pd.DataFrame(
                history,
                columns=[
                    "ID",
                    "Prediction Type",
                    "Result",
                    "Confidence",
                    "Date"
                ]
            )

            st.subheader("📈 Summary")

            total_predictions = len(df)

            disease_count = len(
                df[df["Prediction Type"] == "Disease Detection"]
            )

            crop_count = len(
                df[df["Prediction Type"] == "Crop Recommendation"]
            )

            avg_confidence = df[
                df["Prediction Type"] == "Disease Detection"
            ]["Confidence"].mean()

            if pd.isna(avg_confidence):

                avg_confidence = 0

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Predictions",
                total_predictions
            )

            col2.metric(
                "Disease Detections",
                disease_count
            )

            col3.metric(
                "Crop Recommendations",
                crop_count
            )

            col4.metric(
                "Average Confidence",
                f"{avg_confidence:.2f}%"
            )

            st.divider()

            st.subheader("📊 Prediction Distribution")

            distribution = df[
                "Prediction Type"
            ].value_counts()

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("**Prediction Types**")

                st.bar_chart(distribution)

            with col2:

                st.markdown("**Prediction Results**")

                distribution_df = (
                    distribution
                    .rename("Count")
                    .rename_axis("Prediction Type")
                    .reset_index()
                )

                st.dataframe(
                    distribution_df,
                    use_container_width=True,
                    hide_index=True
                )

            st.divider()

            st.subheader("🎯 Confidence Analysis")

            disease_df = df[
                df["Prediction Type"] == "Disease Detection"
            ].copy()

            if not disease_df.empty:

                st.bar_chart(
                    disease_df.set_index("Result")["Confidence"]
                )

                st.caption(
                    "Confidence values are model scores, not confirmed disease probabilities."
                )

            else:

                st.info(
                    "No disease detection confidence data available."
                )

            st.divider()

            st.subheader("🕒 Recent Prediction History")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("📥 Export Prediction History")

            csv_data = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Prediction History CSV",
                data=csv_data,
                file_name="smart_farming_history.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.info(
                "No prediction history available yet. "
                "Use Disease Detection or Crop Recommendation first."
            )

    except Exception as error:

        st.error(
            f"Could not load dashboard history: {error}"
        )


# =========================================================
# 14. FARM MANAGEMENT
# =========================================================

elif page == "Farm Management":

    st.header("🚜 Smart Farm Management")

    st.write(
        "Manage your farm, crop details, expenses and income."
    )

    tab1, tab2, tab3 = st.tabs([
        "🌱 Farm Records",
        "💰 Income & Expenses",
        "📊 Farm Analytics"
    ])

    # =====================================================
    # TAB 1: FARM RECORD MANAGEMENT
    # =====================================================

    with tab1:

        st.subheader("🌾 Add New Farm Record")

        with st.form("farm_form"):

            farm_name = st.text_input("Farm Name")

            crop_name = st.text_input("Crop Name")

            area_acre = st.number_input(
                "Farm Area (Acres)",
                min_value=0.01,
                value=1.0,
                step=0.5
            )

            sowing_date = st.date_input("Sowing Date")

            harvest_date = st.date_input(
                "Expected Harvest Date"
            )

            irrigation_method = st.selectbox(
                "Irrigation Method",
                [
                    "Drip",
                    "Flood",
                    "Sprinkler",
                    "Rainfed",
                    "Other"
                ]
            )

            notes = st.text_area("Additional Notes")

            save_farm = st.form_submit_button(
                "💾 Save Farm Record",
                use_container_width=True
            )

        if save_farm:

            if not farm_name.strip() or not crop_name.strip():

                st.warning(
                    "Enter both farm name and crop name."
                )

            elif harvest_date < sowing_date:

                st.error(
                    "Harvest date cannot be earlier than sowing date."
                )

            else:

                try:

                    add_farm_record(
                        farm_name.strip(),
                        crop_name.strip(),
                        area_acre,
                        sowing_date,
                        harvest_date,
                        irrigation_method,
                        notes
                    )

                    st.success(
                        "Farm record saved successfully!"
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Error saving farm: {error}"
                    )

        st.divider()

        st.subheader("📋 Your Farm Records")

        try:

            farm_df = get_farm_records()

            if not farm_df.empty:

                st.dataframe(
                    farm_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()

                # EDIT FARM RECORD

                st.subheader("✏️ Edit Farm Record")

                record_ids = farm_df["id"].tolist()

                selected_id = st.selectbox(
                    "Select Farm Record ID",
                    record_ids,
                    key="edit_farm_id"
                )

                selected_record = farm_df[
                    farm_df["id"] == selected_id
                ].iloc[0]

                with st.form("edit_farm_form"):

                    edit_farm_name = st.text_input(
                        "Farm Name",
                        value=str(selected_record["farm_name"])
                    )

                    edit_crop_name = st.text_input(
                        "Crop Name",
                        value=str(selected_record["crop_name"])
                    )

                    edit_area = st.number_input(
                        "Farm Area (Acres)",
                        min_value=0.01,
                        value=max(
                            0.01,
                            float(selected_record["area_acre"])
                        )
                    )

                    edit_sowing_date = st.date_input(
                        "Sowing Date",
                        value=pd.to_datetime(
                            selected_record["sowing_date"]
                        ).date()
                    )

                    edit_harvest_date = st.date_input(
                        "Expected Harvest Date",
                        value=pd.to_datetime(
                            selected_record["harvest_date"]
                        ).date()
                    )

                    irrigation_options = [
                        "Drip",
                        "Flood",
                        "Sprinkler",
                        "Rainfed",
                        "Other"
                    ]

                    current_irrigation = str(
                        selected_record["irrigation_method"]
                    )

                    irrigation_index = (
                        irrigation_options.index(current_irrigation)
                        if current_irrigation in irrigation_options
                        else 0
                    )

                    edit_irrigation = st.selectbox(
                        "Irrigation Method",
                        irrigation_options,
                        index=irrigation_index
                    )

                    edit_notes = st.text_area(
                        "Additional Notes",
                        value=str(selected_record["notes"] or "")
                    )

                    update_farm = st.form_submit_button(
                        "💾 Update Farm Record",
                        use_container_width=True
                    )

                if update_farm:

                    if (
                        not edit_farm_name.strip()
                        or not edit_crop_name.strip()
                    ):

                        st.warning(
                            "Farm name and crop name are required."
                        )

                    elif edit_harvest_date < edit_sowing_date:

                        st.error(
                            "Harvest date cannot be earlier than sowing date."
                        )

                    else:

                        try:

                            update_farm_record(
                                selected_id,
                                edit_farm_name.strip(),
                                edit_crop_name.strip(),
                                edit_area,
                                edit_sowing_date,
                                edit_harvest_date,
                                edit_irrigation,
                                edit_notes
                            )

                            st.success(
                                "Farm record updated successfully!"
                            )

                            st.rerun()

                        except Exception as error:

                            st.error(
                                f"Error updating farm: {error}"
                            )

                st.divider()

                # DELETE FARM RECORD

                st.subheader("🗑️ Delete Farm Record")

                confirm_delete = st.checkbox(
                    "I confirm that I want to delete this record.",
                    key="confirm_farm_delete"
                )

                if st.button(
                    "Delete Selected Farm Record",
                    type="primary",
                    disabled=not confirm_delete,
                    use_container_width=True
                ):

                    try:

                        delete_farm_record(selected_id)

                        st.success(
                            "Farm record deleted successfully!"
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Error deleting farm: {error}"
                        )

            else:

                st.info(
                    "No farm records available yet. "
                    "Add your first farm record."
                )

        except Exception as error:

            st.error(
                f"Could not load farm records: {error}"
            )

    # =====================================================
    # TAB 2: INCOME AND EXPENSES
    # =====================================================

    with tab2:

        st.subheader("💰 Add Financial Record")

        with st.form("finance_form"):

            record_type = st.selectbox(
                "Record Type",
                ["Expense", "Income"]
            )

            if record_type == "Expense":

                category_options = [
                    "Seeds",
                    "Fertilizers",
                    "Pesticides",
                    "Labour",
                    "Irrigation",
                    "Machinery",
                    "Transport",
                    "Other"
                ]

            else:

                category_options = [
                    "Crop Sales",
                    "Vegetable Sales",
                    "Other Income"
                ]

            category = st.selectbox(
                "Category",
                category_options
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=1.0,
                value=1000.0,
                step=100.0
            )

            record_date = st.date_input(
                "Transaction Date"
            )

            finance_notes = st.text_area(
                "Description",
                key="finance_notes"
            )

            save_finance = st.form_submit_button(
                "💾 Save Financial Record",
                use_container_width=True
            )

        if save_finance:

            try:

                add_finance_record(
                    record_type,
                    category,
                    amount,
                    record_date,
                    finance_notes
                )

                st.success(
                    f"{record_type} record saved successfully!"
                )

                st.rerun()

            except Exception as error:

                st.error(
                    f"Could not save financial record: {error}"
                )

        st.divider()

        st.subheader("📋 Financial History")

        try:

            finance_df = get_finance_records()

            if not finance_df.empty:

                st.dataframe(
                    finance_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No financial records available yet."
                )

        except Exception as error:

            st.error(
                f"Could not load financial history: {error}"
            )

    # =====================================================
    # TAB 3: FARM ANALYTICS
    # =====================================================

    with tab3:

        st.subheader("📊 Farm Financial Analytics")

        try:

            finance_df = get_finance_records()

            if not finance_df.empty:

                total_income = finance_df.loc[
                    finance_df["record_type"] == "Income",
                    "amount"
                ].sum()

                total_expense = finance_df.loc[
                    finance_df["record_type"] == "Expense",
                    "amount"
                ].sum()

                profit = total_income - total_expense

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Income",
                    f"₹{total_income:,.2f}"
                )

                col2.metric(
                    "Total Expenses",
                    f"₹{total_expense:,.2f}"
                )

                col3.metric(
                    "Net Balance",
                    f"₹{profit:,.2f}"
                )

                st.divider()

                chart_df = pd.DataFrame({
                    "Type": ["Income", "Expense"],
                    "Amount": [
                        total_income,
                        total_expense
                    ]
                })

                st.subheader("Income vs Expenses")

                st.bar_chart(
                    chart_df.set_index("Type")
                )

                st.subheader("Financial Records")

                st.dataframe(
                    finance_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "📥 Download Financial Report",
                    data=finance_df.to_csv(
                        index=False
                    ).encode("utf-8"),
                    file_name="farm_financial_report.csv",
                    mime="text/csv"
                )

                st.caption(
                    "Net balance is calculated from manually entered "
                    "income and expense records."
                )

            else:

                st.info(
                    "Add income and expense records to see analytics."
                )

        except Exception as error:

            st.error(
                f"Could not calculate farm analytics: {error}"
            )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#718078;
        padding:15px;
    ">
        <b>🌱 AI Smart Farming Assistant</b><br>
        Built using Python, TensorFlow, Streamlit and Machine Learning.<br>
        <small>
            Educational project |
            Verify important farming decisions locally.
        </small>
    </div>
    """,
    unsafe_allow_html=True
)
