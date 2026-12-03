# 🐼 Fit Panda – AI-Powered Food Recognition & Fitness Assistant

Fit Panda is an AI-powered fitness and nutrition application that combines food image recognition, nutritional analysis, and an intelligent fitness chatbot in one platform.

The application helps users identify food items from images, estimate their nutritional values, and receive personalized workout guidance through an AI chatbot.

## 🚀 Key Features

### 1. AI Food Recognition
- Identifies food items from uploaded images.
- Uses a ResNet50 Convolutional Neural Network (CNN).
- Built using transfer learning with ImageNet-pretrained weights.
- Trained on the Food-101 dataset.
- Displays the top three predicted food categories.

### 2. Nutrition Tracking
- Uses a structured nutrition database derived from USDA FoodData Central (FNDDS).
- Retrieves calories, protein, carbohydrates, and fats.
- Supports quantity-based and weight-based calculations.
- Calculates nutritional values using per-100g reference data.

### 3. AI Fitness Chatbot
- Integrated with Google's Gemini API.
- Provides workout plans and exercise recommendations.
- Supports conversational follow-up questions.
- Offers guidance based on fitness goals, experience, and available equipment.

## 🏗️ System Architecture

Fit Panda consists of three main components:

1. **Food Identification:** ResNet50 CNN processes uploaded food images and predicts the food category.
2. **Nutrition Analysis:** The predicted food category is matched with the nutrition database, and a calculator estimates its nutritional values.
3. **Fitness Chatbot:** Gemini API processes user queries and generates conversational fitness and workout guidance.

Streamlit provides the user interface connecting all three components.

## 🛠️ Technologies Used

- Python
- PyTorch
- Torchvision
- ResNet50 CNN
- Streamlit
- Pandas
- Google Gemini API
- Google Gen AI SDK
- USDA FoodData Central (FNDDS)
- Git and GitHub

## 📂 Project Structure

```text
FIT_PANDA/
│
├── app.py
├── src/
│   ├── cnn/
│   ├── nutrition/
│   └── workout/
│
├── data/
│   └── nutrition_database.csv
│
├── models/
│   └── cnn/
│       ├── food_resnet50.pth
│       └── class_names.json
│
├── assets/
├── README.md
├── .gitignore
├── .gitattributes
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/singhtyagiabhinav2510-lgtm/FIT_PANDA #Github Repository Link
cd FIT_PANDA
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 📊 Model Training Results

The food recognition model uses ResNet50 with transfer learning.

Recorded results from the initial training run:

| Metric | Result |
|---|---:|
| Training Accuracy | 45.15% |
| Validation Accuracy | 56.49% |
| Training Loss | 2.3820 |
| Validation Loss | 1.7417 |
| Food Categories | 101 |
| Training Epochs | 1 |

These are preliminary results from one training epoch. Further training and evaluation are required to improve model performance.

## 📚 Dataset and Data Sources

- **Food Recognition:** Food-101 dataset.
- **Nutrition Database:** USDA FoodData Central – Food and Nutrient Database for Dietary Studies (FNDDS).
- **Workout Chatbot:** Google Gemini API.

The Food-101 image dataset is not included in this repository because of its size. It must be downloaded separately for retraining.

## 🔮 Future Improvements

- Improve food recognition accuracy through additional training and optimization.
- Expand the nutrition database to support more food categories.
- Improve the user interface and overall user experience.
- Introduce user authentication and personal profiles.
- Store food logs, nutrition history, and workout progress using a backend database.
- Add personalized nutrition and fitness recommendations.
- Deploy the application online.

## 👨‍💻 Project Information

**Project Name:** Fit Panda  
**Domain:** Artificial Intelligence, Machine Learning, Nutrition and Fitness  
**Interface:** Streamlit

---

*Fit Panda aims to bring food recognition, nutrition tracking, and AI-powered fitness assistance together in a single application.*