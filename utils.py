from datetime import date


CALORIE_LOOKUP = {
    "oatmeal": 150,
    "eggs": 155,
    "banana": 105,
    "toast": 80,
    "salad": 180,
    "rice": 205,
    "grilled chicken": 220,
    "chicken": 220,
    "fish": 200,
    "yogurt": 95,
    "smoothie": 180,
    "sandwich": 250,
    "burger": 354,
    "pizza": 285,
    "pasta": 310,
    "lentils": 230,
    "nuts": 170,
}

CARB_HEAVY_ITEMS = {
    "rice",
    "pasta",
    "pizza",
    "toast",
    "sandwich",
    "burger",
    "banana",
    "oatmeal",
}

PROTEIN_RICH_ITEMS = {
    "eggs",
    "grilled chicken",
    "chicken",
    "fish",
    "lentils",
    "yogurt",
}

SLOGANS = {
    0: "Monday momentum starts with one healthy choice.",
    1: "Tuesday tip: fuel your body with intention.",
    2: "Wednesday wins come from steady habits.",
    3: "Thursday is for progress, not perfection.",
    4: "Friday fuel can still be smart and satisfying.",
    5: "Saturday strength grows with every balanced meal.",
    6: "Sunday reset: nourish yourself for the week ahead.",
}

WORKOUT_PROFILES = {
    "beginner": {
        "label": "Beginner Gym",
        "description": "Simple machine and bodyweight sessions for building consistency.",
        "days": {
            "Monday": {
                "focus": "Chest + Core",
                "goal": "Learn pressing form and add steady core work.",
                "exercises": [
                    "Machine Chest Press - 3 sets x 10 reps",
                    "Incline Push-Ups - 3 sets x 12 reps",
                    "Dumbbell Floor Press - 3 sets x 10 reps",
                    "Cable Chest Fly - 2 sets x 12 reps",
                    "Front Plank - 3 rounds x 30 seconds",
                    "Mountain Climbers - 3 sets x 20 seconds",
                ],
            },
            "Tuesday": {
                "focus": "Back + Core",
                "goal": "Strengthen your upper back with beginner-friendly pulling moves.",
                "exercises": [
                    "Lat Pulldown - 3 sets x 10 reps",
                    "Seated Cable Row - 3 sets x 10 reps",
                    "Supported Dumbbell Row - 3 sets x 12 reps",
                    "Face Pull - 2 sets x 15 reps",
                    "Dead Bug - 3 sets x 10 reps per side",
                    "Russian Twists - 3 sets x 16 reps",
                ],
            },
            "Wednesday": {
                "focus": "Legs + Core",
                "goal": "Build lower-body confidence while keeping the core active.",
                "exercises": [
                    "Goblet Squat - 3 sets x 10 reps",
                    "Leg Press - 3 sets x 12 reps",
                    "Walking Lunges - 2 sets x 10 reps per leg",
                    "Calf Raises - 3 sets x 15 reps",
                    "Leg Raises - 3 sets x 12 reps",
                    "Plank - 3 rounds x 30 seconds",
                ],
            },
            "Thursday": {
                "focus": "Shoulders + Core",
                "goal": "Improve shoulder control and build a stronger midsection.",
                "exercises": [
                    "Seated Dumbbell Press - 3 sets x 10 reps",
                    "Lateral Raise - 3 sets x 12 reps",
                    "Front Raise - 2 sets x 12 reps",
                    "Rear Delt Fly - 2 sets x 12 reps",
                    "Bicycle Crunches - 3 sets x 16 reps",
                    "Knee Tucks - 3 sets x 12 reps",
                ],
            },
            "Friday": {
                "focus": "Arms + Core",
                "goal": "Train biceps and triceps, then finish with a core circuit.",
                "exercises": [
                    "Dumbbell Curl - 3 sets x 12 reps",
                    "Hammer Curl - 2 sets x 12 reps",
                    "Cable Tricep Pushdown - 3 sets x 12 reps",
                    "Bench Dips - 2 sets x 10 reps",
                    "Heel Touches - 3 sets x 20 reps",
                    "Plank Shoulder Taps - 3 sets x 16 taps",
                ],
            },
            "Saturday": {
                "focus": "Glutes + Core",
                "goal": "Wake up the glutes and improve balance through core work.",
                "exercises": [
                    "Glute Bridge - 3 sets x 15 reps",
                    "Hip Thrust - 3 sets x 10 reps",
                    "Step-Ups - 3 sets x 10 reps per leg",
                    "Bodyweight Romanian Deadlift - 2 sets x 12 reps",
                    "Reverse Crunch - 3 sets x 12 reps",
                    "Side Plank - 3 rounds x 20 seconds per side",
                ],
            },
            "Sunday": {
                "focus": "Cardio + Core",
                "goal": "Keep moving, burn calories, and recover actively.",
                "exercises": [
                    "Brisk Walk - 25 minutes",
                    "Stationary Bike - 10 minutes",
                    "High Knees - 3 sets x 20 seconds",
                    "Toe Touch Crunch - 3 sets x 12 reps",
                    "Flutter Kicks - 3 sets x 20 seconds",
                    "Stretch and Cooldown - 10 minutes",
                ],
            },
        },
    },
    "intermediate": {
        "label": "Intermediate Gym",
        "description": "Higher-volume gym sessions for users ready for more challenge.",
        "days": {
            "Monday": {
                "focus": "Chest + Core",
                "goal": "Push chest strength while using core finishers to support fat loss.",
                "exercises": [
                    "Barbell Bench Press - 4 sets x 8 reps",
                    "Incline Dumbbell Press - 4 sets x 10 reps",
                    "Weighted Push-Ups - 3 sets x 12 reps",
                    "Cable Fly - 3 sets x 12 reps",
                    "Plank - 3 rounds x 45 seconds",
                    "Mountain Climbers - 3 sets x 30 seconds",
                ],
            },
            "Tuesday": {
                "focus": "Back + Core",
                "goal": "Build pulling strength and reinforce posture with direct core work.",
                "exercises": [
                    "Lat Pulldown - 4 sets x 10 reps",
                    "Seated Row - 3 sets x 10 reps",
                    "One-Arm Dumbbell Row - 3 sets x 12 reps",
                    "Face Pulls - 3 sets x 15 reps",
                    "Dead Bug - 3 sets x 12 reps per side",
                    "Russian Twists - 3 sets x 20 reps",
                ],
            },
            "Wednesday": {
                "focus": "Legs + Core",
                "goal": "Develop lower-body strength while keeping the midsection engaged.",
                "exercises": [
                    "Barbell Squat - 4 sets x 8 reps",
                    "Walking Lunges - 3 sets x 12 reps per leg",
                    "Romanian Deadlift - 3 sets x 10 reps",
                    "Leg Press - 3 sets x 12 reps",
                    "Calf Raises - 4 sets x 20 reps",
                    "Leg Raises - 3 sets x 15 reps",
                ],
            },
            "Thursday": {
                "focus": "Shoulders + Core",
                "goal": "Train strong shoulders and add dedicated ab volume.",
                "exercises": [
                    "Overhead Press - 4 sets x 8 reps",
                    "Lateral Raise - 3 sets x 15 reps",
                    "Front Raise - 3 sets x 12 reps",
                    "Rear Delt Fly - 3 sets x 15 reps",
                    "Russian Twists - 3 sets x 20 reps",
                    "Hanging Knee Raises - 3 sets x 12 reps",
                ],
            },
            "Friday": {
                "focus": "Arms + Core",
                "goal": "Increase arm volume and finish with calorie-burning core circuits.",
                "exercises": [
                    "Barbell Curl - 4 sets x 10 reps",
                    "Hammer Curl - 3 sets x 12 reps",
                    "Tricep Pushdown - 4 sets x 12 reps",
                    "Overhead Tricep Extension - 3 sets x 12 reps",
                    "Bicycle Crunches - 3 sets x 20 reps",
                    "Plank Shoulder Taps - 3 sets x 20 taps",
                ],
            },
            "Saturday": {
                "focus": "Glutes + Core",
                "goal": "Train glutes hard while keeping the trunk strong and stable.",
                "exercises": [
                    "Hip Thrust - 4 sets x 10 reps",
                    "Bulgarian Split Squat - 3 sets x 10 reps per leg",
                    "Glute Bridge - 3 sets x 15 reps",
                    "Cable Kickbacks - 3 sets x 12 reps per leg",
                    "Reverse Crunch - 3 sets x 15 reps",
                    "Side Plank - 3 rounds x 30 seconds per side",
                ],
            },
            "Sunday": {
                "focus": "Cardio + Core",
                "goal": "Use a lighter day to stay active and drive extra calorie burn.",
                "exercises": [
                    "Brisk Walk or Jog - 25 minutes",
                    "Jump Rope - 5 rounds x 1 minute",
                    "High Knees - 3 sets x 30 seconds",
                    "Toe Touch Crunch - 3 sets x 15 reps",
                    "Flutter Kicks - 3 sets x 25 seconds",
                    "Stretch and Cooldown - 10 minutes",
                ],
            },
        },
    },
    "home": {
        "label": "Home Workout",
        "description": "No-equipment sessions built for home training and consistency.",
        "days": {
            "Monday": {
                "focus": "Chest + Core",
                "goal": "Train chest at home with bodyweight pushing and core finishers.",
                "exercises": [
                    "Push-Ups - 4 sets x 12 reps",
                    "Wide Push-Ups - 3 sets x 10 reps",
                    "Incline Push-Ups on Chair - 3 sets x 12 reps",
                    "Slow Tempo Push-Ups - 2 sets x 8 reps",
                    "Front Plank - 3 rounds x 40 seconds",
                    "Mountain Climbers - 3 sets x 25 seconds",
                ],
            },
            "Tuesday": {
                "focus": "Back + Core",
                "goal": "Strengthen the back with home-friendly pulling patterns and core drills.",
                "exercises": [
                    "Superman Hold - 3 sets x 20 seconds",
                    "Towel Rows - 3 sets x 12 reps",
                    "Reverse Snow Angels - 3 sets x 12 reps",
                    "Doorframe Row Hold - 3 sets x 20 seconds",
                    "Dead Bug - 3 sets x 10 reps per side",
                    "Russian Twists - 3 sets x 20 reps",
                ],
            },
            "Wednesday": {
                "focus": "Legs + Core",
                "goal": "Build strong legs at home while challenging the midsection.",
                "exercises": [
                    "Bodyweight Squats - 4 sets x 15 reps",
                    "Reverse Lunges - 3 sets x 12 reps per leg",
                    "Wall Sit - 3 rounds x 40 seconds",
                    "Calf Raises - 4 sets x 20 reps",
                    "Leg Raises - 3 sets x 15 reps",
                    "Plank - 3 rounds x 35 seconds",
                ],
            },
            "Thursday": {
                "focus": "Shoulders + Core",
                "goal": "Use bodyweight control to train shoulders and abs together.",
                "exercises": [
                    "Pike Push-Ups - 3 sets x 10 reps",
                    "Arm Circles - 3 rounds x 30 seconds",
                    "Wall Handstand Hold - 3 rounds x 20 seconds",
                    "Shoulder Taps - 3 sets x 20 taps",
                    "Bicycle Crunches - 3 sets x 20 reps",
                    "Knee Tucks - 3 sets x 15 reps",
                ],
            },
            "Friday": {
                "focus": "Arms + Core",
                "goal": "Keep the arms working at home and finish with fast core work.",
                "exercises": [
                    "Diamond Push-Ups - 3 sets x 10 reps",
                    "Chair Dips - 3 sets x 12 reps",
                    "Backpack Curl - 3 sets x 12 reps",
                    "Backpack Hammer Curl - 3 sets x 12 reps",
                    "Heel Touches - 3 sets x 24 reps",
                    "Plank Shoulder Taps - 3 sets x 20 taps",
                ],
            },
            "Saturday": {
                "focus": "Glutes + Core",
                "goal": "Target glutes and hips with simple home exercises plus core work.",
                "exercises": [
                    "Glute Bridge - 4 sets x 15 reps",
                    "Single-Leg Glute Bridge - 3 sets x 10 reps per leg",
                    "Donkey Kicks - 3 sets x 15 reps per leg",
                    "Fire Hydrants - 3 sets x 15 reps per leg",
                    "Reverse Crunch - 3 sets x 15 reps",
                    "Side Plank - 3 rounds x 25 seconds per side",
                ],
            },
            "Sunday": {
                "focus": "Cardio + Core",
                "goal": "Use home cardio intervals and core work to end the week strong.",
                "exercises": [
                    "March or Jog in Place - 5 rounds x 2 minutes",
                    "Jumping Jacks - 4 sets x 30 seconds",
                    "High Knees - 3 sets x 30 seconds",
                    "Toe Touch Crunch - 3 sets x 15 reps",
                    "Flutter Kicks - 3 sets x 25 seconds",
                    "Stretch and Cooldown - 10 minutes",
                ],
            },
        },
    },
}


def calculate_bmi(height_cm, weight_kg):
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive numbers.")

    height_m = height_cm / 100
    bmi_value = weight_kg / (height_m * height_m)

    if bmi_value < 18.5:
        category = "Underweight"
    elif bmi_value < 25:
        category = "Healthy"
    elif bmi_value < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return round(bmi_value, 1), category


def estimate_calories(food_item):
    normalized = food_item.strip().lower()

    if normalized in CALORIE_LOOKUP:
        return CALORIE_LOOKUP[normalized]

    for item_name, calories in CALORIE_LOOKUP.items():
        if item_name in normalized:
            return calories

    return 220


def suggest_next_meal(meal_logs):
    if not meal_logs:
        return "Start light with a balanced breakfast like eggs, fruit, and yogurt."

    latest_meal = meal_logs[-1]
    latest_food = latest_meal.food_item.lower()
    meal_type = latest_meal.meal_type.lower()

    if any(item in latest_food for item in CARB_HEAVY_ITEMS):
        return f"Your {meal_type} leaned high-carb, so a protein-rich next meal like grilled chicken, lentils, or eggs would help balance it."

    if any(item in latest_food for item in PROTEIN_RICH_ITEMS):
        return f"Your {meal_type} was protein-focused, so pair the next meal with fiber-rich carbs like brown rice, oats, or vegetables."

    if latest_meal.calories > 500:
        return "That was a heavier meal, so consider something lighter next like salad, yogurt, or fruit."

    return "You are on a steady track. Keep the next meal balanced with protein, fiber, and hydration."


def get_daily_slogan(current_date=None):
    current_date = current_date or date.today()
    return SLOGANS[current_date.weekday()]


def calorie_progress_percent(total_calories, target=2000):
    percent = int((total_calories / target) * 100) if target else 0
    return max(0, min(percent, 100))


def get_workout_profile_keys():
    return list(WORKOUT_PROFILES.keys())


def get_workout_profiles():
    return WORKOUT_PROFILES


def get_weekly_workout_plan(profile_name="intermediate"):
    if profile_name not in WORKOUT_PROFILES:
        profile_name = "intermediate"
    return WORKOUT_PROFILES[profile_name]["days"]


def get_workout_day_names(profile_name="intermediate"):
    return list(get_weekly_workout_plan(profile_name).keys())


def get_workout_for_day(day_name=None, current_date=None, profile_name="intermediate"):
    weekly_plan = get_weekly_workout_plan(profile_name)

    if day_name and day_name in weekly_plan:
        selected_day = day_name
    else:
        current_date = current_date or date.today()
        selected_day = get_workout_day_names(profile_name)[current_date.weekday()]

    workout = weekly_plan[selected_day]
    return selected_day, workout
