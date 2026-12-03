import streamlit as st
import tempfile
import os
from pathlib import Path

from src.cnn.predict import predict_food
from src.nutrition.database import get_all_foods
from src.nutrition.calculator import calculate_nutrition
from src.workout.workout_generator import get_workout_response
from src.workout.gemini_chatbot import send_message

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Fit Panda | AI Food & Fitness",
    page_icon="🐼",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "workout_messages" not in st.session_state:
    st.session_state.workout_messages = []

if "predictions" not in st.session_state:
    st.session_state.predictions = None

if "nutrition_result" not in st.session_state:
    st.session_state.nutrition_result = None
if "workout_messages" not in st.session_state:
    st.session_state.workout_messages = []

if "gemini_previous_interaction_id" not in st.session_state:
    st.session_state.gemini_previous_interaction_id = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("🐼 Fit Panda")
    st.caption("AI Food & Fitness Assistant")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🍎 Food Recognition")
    st.markdown("🥗 Nutrition Tracker")
    st.markdown("🏋️ Workout Assistant")

    st.divider()

    st.info(
        "Your personal assistant for food "
        "recognition and nutrition tracking."
    )


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("🐼 Welcome to Fit Panda")

st.write(
    "Recognize your food, calculate its nutrition, "
    "and take a step towards a healthier lifestyle."
)

st.divider()


# --------------------------------------------------
# DASHBOARD OVERVIEW
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Food Recognition", "ResNet50 CNN")

with col2:
    st.metric("Nutrition Tracking", "Enabled")

with col3:
    st.metric("Measurement Modes", "2")


st.divider()


# --------------------------------------------------
# FOOD RECOGNITION SECTION
# --------------------------------------------------

st.header("🍎 Food Recognition")

st.write(
    "Upload an image of your food. "
    "Fit Panda will identify the food category."
)

uploaded_file = st.file_uploader(
    "Upload your food image",
    type=["jpg", "jpeg", "png", "webp"]
)


if uploaded_file is not None:

    image_bytes = uploaded_file.getvalue()

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            image_bytes,
            caption="Uploaded Food Image",
            use_container_width=True
        )

    with col2:
        st.subheader("Image Details")
        st.write("Filename:", uploaded_file.name)
        st.write(
            "File size:",
            round(len(image_bytes) / 1024, 2),
            "KB"
        )

        if st.button(
            "🔍 Identify Food",
            type="primary",
            use_container_width=True
        ):

            temp_path = None

            try:
                suffix = Path(uploaded_file.name).suffix or ".jpg"

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:

                    temp_file.write(image_bytes)
                    temp_path = temp_file.name

                with st.spinner("Analyzing your food image..."):

                    predictions = predict_food(temp_path)

                st.session_state.predictions = predictions
                st.session_state.nutrition_result = None

                st.success("Food recognition completed!")

            except Exception as error:
                st.error(f"Recognition failed: {error}")

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


# --------------------------------------------------
# PREDICTION RESULTS
# --------------------------------------------------

if st.session_state.predictions is not None:

    st.divider()

    st.subheader("🎯 Food Recognition Results")

    predictions = st.session_state.predictions

    prediction_columns = st.columns(len(predictions))

    for i, prediction in enumerate(predictions):

        with prediction_columns[i]:

            st.metric(
                label=f"Prediction {i + 1}",
                value=prediction["food"],
                delta=f"{prediction['confidence']}% confidence"
            )

    st.divider()


    # --------------------------------------------------
    # NUTRITION TRACKER
    # --------------------------------------------------

    st.header("🥗 Nutrition Calculator")

    st.write(
        "Confirm the food category and enter its "
        "quantity or weight to calculate nutrition."
    )

    available_foods = get_all_foods()

    predicted_food_names = [
        item["food"] for item in predictions
    ]

    matching_foods = [
        food for food in predicted_food_names
        if food in available_foods
    ]

    default_food = (
        matching_foods[0]
        if matching_foods
        else available_foods[0]
    )

    default_index = available_foods.index(default_food)

    with st.form("nutrition_form"):

        selected_food = st.selectbox(
            "Confirm or select your food",
            options=available_foods,
            index=default_index
        )

        measurement = st.radio(
            "Choose measurement method",
            ["Count-based", "Weight-based"],
            horizontal=True
        )

        if measurement == "Count-based":

            quantity = st.number_input(
                "Number of units",
                min_value=1,
                value=1,
                step=1
            )

        else:

            weight = st.number_input(
                "Food weight (grams)",
                min_value=1.0,
                value=100.0,
                step=10.0
            )

        calculate_button = st.form_submit_button(
            "Calculate Nutrition",
            type="primary",
            use_container_width=True
        )

        if calculate_button:

            try:

                if measurement == "Count-based":

                    result = calculate_nutrition(
                        selected_food,
                        quantity=quantity
                    )

                else:

                    result = calculate_nutrition(
                        selected_food,
                        weight_g=weight
                    )

                st.session_state.nutrition_result = result

            except (ValueError, KeyError) as error:

                st.session_state.nutrition_result = None
                st.error(str(error))


# --------------------------------------------------
# NUTRITION REPORT
# --------------------------------------------------

if st.session_state.nutrition_result is not None:

    result = st.session_state.nutrition_result

    st.divider()

    st.header("📊 Your Nutrition Report")

    st.write(
        f"Food: **{result['food']}** | "
        f"Total weight: **{result['total_weight_g']} g**"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🔥 Calories",
            f"{result['calories']} kcal"
        )

    with col2:
        st.metric(
            "💪 Protein",
            f"{result['protein']} g"
        )

    with col3:
        st.metric(
            "🍞 Carbohydrates",
            f"{result['carbs']} g"
        )

    with col4:
        st.metric(
            "🥑 Fat",
            f"{result['fat']} g"
        )

    st.success("Nutrition calculation completed!")




# ==========================================
# FIT PANDA AI WORKOUT CHATBOT
# ==========================================

st.markdown("---")
st.header("🤖 Fit Panda AI Workout Assistant")

st.write(
    "Ask me anything about workouts, exercises, "
    "gym routines, muscle building and fitness!"
)

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.workout_messages = []
    st.session_state.gemini_previous_interaction_id = None
    st.rerun()

# Display previous conversation
for message in st.session_state.workout_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_prompt = st.chat_input(
    "Ask Fit Panda AI about your workout..."
)

if user_prompt:

    # Display and store user message
    st.session_state.workout_messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Get Gemini response
    try:
        with st.spinner("Fit Panda AI is thinking..."):

            response, interaction_id = send_message(
                user_prompt,
                previous_interaction_id=
                st.session_state.gemini_previous_interaction_id
            )

            st.session_state.gemini_previous_interaction_id = interaction_id

        # Store assistant response
        st.session_state.workout_messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    except Exception as error:
        st.error(f"Unable to get AI response: {error}")



# --------------------------------------------------
# FITNESS PROGRESS
# --------------------------------------------------

st.divider()

st.header("📈 Fitness Progress")

st.write(
    "Track your nutritional intake and "
    "fitness progress."
)

st.caption("Progress tracking coming soon")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Fit Panda | AI-powered Food Recognition, "
    "Nutrition Tracking and Workout Assistant"
)

