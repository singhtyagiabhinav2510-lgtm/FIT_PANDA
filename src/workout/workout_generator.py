import random


# --------------------------------------------------
# WORKOUT EXERCISE DATABASE
# --------------------------------------------------

BODYWEIGHT_EXERCISES = {
    "upper": [
        ("Push-ups", "3 sets × 10-12 reps"),
        ("Pike push-ups", "3 sets × 8-10 reps"),
        ("Diamond push-ups", "3 sets × 8-10 reps"),
        ("Plank shoulder taps", "3 sets × 12 reps"),
        ("Superman hold", "3 sets × 20 seconds"),
    ],
    "lower": [
        ("Bodyweight squats", "3 sets × 15 reps"),
        ("Reverse lunges", "3 sets × 10 each leg"),
        ("Glute bridges", "3 sets × 15 reps"),
        ("Calf raises", "3 sets × 20 reps"),
        ("Wall sit", "3 sets × 30 seconds"),
    ],
    "core": [
        ("Plank", "3 sets × 30 seconds"),
        ("Crunches", "3 sets × 15 reps"),
        ("Leg raises", "3 sets × 10 reps"),
        ("Mountain climbers", "3 sets × 20 reps"),
        ("Dead bug", "3 sets × 12 reps"),
    ],
    "full": [
        ("Jumping jacks", "3 sets × 30 seconds"),
        ("Push-ups", "3 sets × 10 reps"),
        ("Bodyweight squats", "3 sets × 15 reps"),
        ("Mountain climbers", "3 sets × 20 reps"),
        ("Plank", "3 sets × 30 seconds"),
    ]
}


GYM_EXERCISES = {
    "upper": [
        ("Bench press", "3 sets × 10 reps"),
        ("Lat pulldown", "3 sets × 12 reps"),
        ("Shoulder press", "3 sets × 10 reps"),
        ("Seated cable row", "3 sets × 12 reps"),
        ("Bicep curls", "3 sets × 12 reps"),
    ],
    "lower": [
        ("Barbell squats", "3 sets × 10 reps"),
        ("Leg press", "3 sets × 12 reps"),
        ("Leg curls", "3 sets × 12 reps"),
        ("Leg extensions", "3 sets × 12 reps"),
        ("Calf raises", "3 sets × 15 reps"),
    ],
    "push": [
        ("Bench press", "3 sets × 10 reps"),
        ("Incline dumbbell press", "3 sets × 10 reps"),
        ("Shoulder press", "3 sets × 10 reps"),
        ("Lateral raises", "3 sets × 12 reps"),
        ("Triceps pushdowns", "3 sets × 12 reps"),
    ],
    "pull": [
        ("Lat pulldown", "3 sets × 12 reps"),
        ("Seated cable row", "3 sets × 12 reps"),
        ("Face pulls", "3 sets × 12 reps"),
        ("Bicep curls", "3 sets × 12 reps"),
        ("Hammer curls", "3 sets × 12 reps"),
    ],
    "core": [
        ("Cable crunches", "3 sets × 15 reps"),
        ("Hanging knee raises", "3 sets × 10 reps"),
        ("Plank", "3 sets × 30 seconds"),
        ("Russian twists", "3 sets × 20 reps"),
    ],
    "full": [
        ("Squats", "3 sets × 10 reps"),
        ("Bench press", "3 sets × 10 reps"),
        ("Lat pulldown", "3 sets × 12 reps"),
        ("Dumbbell shoulder press", "3 sets × 10 reps"),
        ("Plank", "3 sets × 30 seconds"),
    ]
}


# --------------------------------------------------
# WORKOUT PLAN GENERATOR
# --------------------------------------------------

def generate_workout_plan(user_message):

    message = user_message.lower()

    # Detect workout type
    if any(word in message for word in ["bodyweight", "home", "no equipment", "at home"]):
        workout_type = "bodyweight"
        exercise_database = BODYWEIGHT_EXERCISES
    else:
        workout_type = "gym"
        exercise_database = GYM_EXERCISES

    # Detect fitness level
    if "advanced" in message:
        level = "Advanced"
    elif "intermediate" in message:
        level = "Intermediate"
    else:
        level = "Beginner"

    # Detect number of days
    if "5 day" in message or "5-day" in message or "five day" in message:
        days = 5
    elif "4 day" in message or "4-day" in message or "four day" in message:
        days = 4
    else:
        days = 3

    # Detect fitness goal
    if any(word in message for word in ["muscle", "muscle gain", "hypertrophy"]):
        goal = "Muscle building"
    elif any(word in message for word in ["fat loss", "lose weight", "weight loss"]):
        goal = "Fat loss"
    elif any(word in message for word in ["strength", "strong"]):
        goal = "Strength"
    else:
        goal = "General fitness"

    # Workout split
    if workout_type == "bodyweight":
        splits = ["upper", "lower", "core", "full", "upper"]
    elif days == 3:
        splits = ["push", "pull", "lower"]
    elif days == 4:
        splits = ["upper", "lower", "push", "pull"]
    else:
        splits = ["push", "pull", "lower", "upper", "core"]

    # Adjust reps for experience level
    rep_adjustment = {
        "Beginner": "Start with 2-3 sets and controlled repetitions",
        "Intermediate": "Use the listed sets and repetitions",
        "Advanced": "Use the listed sets and repetitions only if recovery and technique are good"
    }

    plan = {
        "workout_type": workout_type,
        "level": level,
        "goal": goal,
        "days": days,
        "schedule": []
    }

    for day in range(days):

        category = splits[day]
        exercises = exercise_database[category]

        # Select exercises without repeating within a workout
        selected = random.sample(
            exercises,
            min(4, len(exercises))
        )

        plan["schedule"].append({
            "day": day + 1,
            "category": category.title(),
            "exercises": selected
        })

    plan["guidance"] = rep_adjustment[level]

    return plan


# --------------------------------------------------
# CHATBOT RESPONSE
# --------------------------------------------------

def get_workout_response(user_message):

    message = user_message.lower()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return (
            "Hello! I'm Fit Panda's Workout Assistant. "
            "I can create gym or bodyweight workout plans. "
            "Tell me your fitness level, goal and how many days "
            "you want to train."
        )

    if any(word in message for word in ["help", "what can you do"]):
        return (
            "I can generate beginner, intermediate and advanced "
            "workout plans for home or gym training. "
            "For example: 'Create a beginner 4-day gym plan for muscle gain.'"
        )

    plan = generate_workout_plan(user_message)

    return plan
