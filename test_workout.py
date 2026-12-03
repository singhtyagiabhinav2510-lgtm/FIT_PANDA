from src.workout.workout_generator import get_workout_response

response = get_workout_response(
    "Create a beginner 3-day bodyweight workout for fat loss"
)

print(response)