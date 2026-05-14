from datetime import date, datetime

from flask import jsonify, render_template, request

from models import BMIRecord, MealLog, User, db
from utils import (
    calculate_bmi,
    calorie_progress_percent,
    estimate_calories,
    get_daily_slogan,
    get_workout_day_names,
    get_workout_for_day,
    get_workout_profile_keys,
    get_workout_profiles,
    get_weekly_workout_plan,
    suggest_next_meal,
)


def get_or_create_user():
    user = User.query.first()
    if not user:
        user = User()
        db.session.add(user)
        db.session.commit()
    return user


def parse_date(value):
    if not value:
        return date.today()
    return datetime.strptime(value, "%Y-%m-%d").date()


def wants_json():
    return request.headers.get("X-Requested-With") == "XMLHttpRequest"


def serialize_meal_logs(meal_logs):
    return [
        {
            "meal_type": meal.meal_type,
            "food_item": meal.food_item,
            "calories": meal.calories,
            "meal_date": meal.meal_date.isoformat(),
        }
        for meal in meal_logs
    ]


def serialize_bmi_record(record):
    if not record:
        return None

    return {
        "value": record.get("value") if isinstance(record, dict) else record.bmi_value,
        "category": record["category"] if isinstance(record, dict) else record.category,
    }


def serialize_workout_summary(workout_profile, workout_profiles, workout_day, workout, weekly_workout_plan):
    return {
        "workout_profile": workout_profile,
        "workout_profile_label": workout_profiles[workout_profile]["label"],
        "workout_profile_description": workout_profiles[workout_profile]["description"],
        "workout_profiles": [
            {
                "key": profile_key,
                "label": profile["label"],
                "description": profile["description"],
                "active": profile_key == workout_profile,
            }
            for profile_key, profile in workout_profiles.items()
        ],
        "active_workout_day": workout_day,
        "active_workout": {
            "focus": workout["focus"],
            "goal": workout["goal"],
            "exercises": workout["exercises"],
        },
        "weekly_workout_plan": [
            {
                "day_name": day_name,
                "focus": plan["focus"],
                "goal": plan["goal"],
                "active": day_name == workout_day,
            }
            for day_name, plan in weekly_workout_plan.items()
        ],
    }


def dashboard_context(
    user,
    selected_date=None,
    bmi_result=None,
    suggestion=None,
    error=None,
    workout_day=None,
    workout_profile=None,
):
    selected_date = selected_date or date.today()
    workout_profile = workout_profile or "intermediate"
    meal_logs = (
        MealLog.query.filter_by(user_id=user.id, meal_date=selected_date)
        .order_by(MealLog.created_at.asc())
        .all()
    )
    latest_bmi = (
        BMIRecord.query.filter_by(user_id=user.id)
        .order_by(BMIRecord.recorded_on.desc(), BMIRecord.created_at.desc())
        .first()
    )
    total_calories = sum(log.calories for log in meal_logs)
    workout_profiles = get_workout_profiles()
    active_workout_day, active_workout = get_workout_for_day(
        workout_day,
        profile_name=workout_profile,
    )

    return {
        "user": user,
        "selected_date": selected_date,
        "meal_logs": meal_logs,
        "latest_bmi": latest_bmi,
        "bmi_result": bmi_result,
        "suggestion": suggestion,
        "error": error,
        "total_calories": total_calories,
        "calorie_progress": calorie_progress_percent(total_calories),
        "workout_profile": workout_profile,
        "workout_profile_keys": get_workout_profile_keys(),
        "workout_profiles": workout_profiles,
        "workout_day_names": get_workout_day_names(workout_profile),
        "weekly_workout_plan": get_weekly_workout_plan(workout_profile),
        "active_workout_day": active_workout_day,
        "active_workout": active_workout,
    }


def dashboard_json(context):
    return {
        "selected_date": context["selected_date"].isoformat(),
        "latest_bmi": serialize_bmi_record(context["bmi_result"] or context["latest_bmi"]),
        "suggestion": context["suggestion"],
        "error": context["error"],
        "total_calories": context["total_calories"],
        "calorie_progress": context["calorie_progress"],
        "meal_logs": serialize_meal_logs(context["meal_logs"]),
        **serialize_workout_summary(
            context["workout_profile"],
            context["workout_profiles"],
            context["active_workout_day"],
            context["active_workout"],
            context["weekly_workout_plan"],
        ),
    }


def init_routes(app):
    @app.context_processor
    def inject_slogan():
        return {"daily_slogan": get_daily_slogan()}

    @app.route("/", methods=["GET"])
    def index():
        user = get_or_create_user()
        return render_template("index.html", **dashboard_context(user))

    @app.route("/bmi", methods=["POST"])
    def bmi():
        user = get_or_create_user()

        try:
            height_cm = float(request.form.get("height_cm", "0"))
            weight_kg = float(request.form.get("weight_kg", "0"))
            bmi_value, category = calculate_bmi(height_cm, weight_kg)

            user.height_cm = height_cm
            user.weight_kg = weight_kg

            record = BMIRecord(user_id=user.id, bmi_value=bmi_value, category=category)
            db.session.add(record)
            db.session.commit()

            bmi_result = {"value": bmi_value, "category": category}
            context = dashboard_context(user, bmi_result=bmi_result)
            if wants_json():
                return jsonify(dashboard_json(context))
            return render_template("index.html", **context)
        except ValueError as exc:
            db.session.rollback()
            context = dashboard_context(user, error=str(exc))
            if wants_json():
                return jsonify(dashboard_json(context)), 400
            return render_template("index.html", **context)

    @app.route("/log-meal", methods=["POST"])
    def log_meal():
        user = get_or_create_user()

        try:
            meal_type = request.form.get("meal_type", "").strip()
            food_item = request.form.get("food_item", "").strip()
            meal_date = parse_date(request.form.get("meal_date"))
            calories_value = request.form.get("calories", "").strip()

            if not meal_type or not food_item:
                raise ValueError("Meal type and food item are required.")

            calories = int(calories_value) if calories_value else estimate_calories(food_item)

            meal_log = MealLog(
                user_id=user.id,
                meal_type=meal_type,
                food_item=food_item,
                calories=calories,
                meal_date=meal_date,
            )
            db.session.add(meal_log)
            db.session.commit()

            context = dashboard_context(user, selected_date=meal_date)
            if wants_json():
                return jsonify(dashboard_json(context))
            return render_template("index.html", **context)
        except ValueError as exc:
            db.session.rollback()
            selected_date = parse_date(request.form.get("meal_date"))
            context = dashboard_context(user, selected_date=selected_date, error=str(exc))
            if wants_json():
                return jsonify(dashboard_json(context)), 400
            return render_template("index.html", **context)

    @app.route("/suggest", methods=["POST"])
    def suggest():
        user = get_or_create_user()
        selected_date = parse_date(request.form.get("meal_date"))
        meal_logs = (
            MealLog.query.filter_by(user_id=user.id, meal_date=selected_date)
            .order_by(MealLog.created_at.asc())
            .all()
        )
        suggestion = suggest_next_meal(meal_logs)
        context = dashboard_context(user, selected_date=selected_date, suggestion=suggestion)
        if wants_json():
            return jsonify(dashboard_json(context))
        return render_template("index.html", **context)

    @app.route("/workout", methods=["POST"])
    def workout():
        user = get_or_create_user()
        workout_day = request.form.get("workout_day", "").strip()
        workout_profile = request.form.get("workout_profile", "").strip() or "intermediate"
        selected_date = parse_date(request.form.get("meal_date"))
        context = dashboard_context(
            user,
            selected_date=selected_date,
            workout_day=workout_day,
            workout_profile=workout_profile,
        )
        if wants_json():
            return jsonify(dashboard_json(context))
        return render_template("index.html", **context)

    @app.route("/history", methods=["GET"])
    def history():
        user = get_or_create_user()
        meal_logs = (
            MealLog.query.filter_by(user_id=user.id)
            .order_by(MealLog.meal_date.desc(), MealLog.created_at.desc())
            .all()
        )
        bmi_records = (
            BMIRecord.query.filter_by(user_id=user.id)
            .order_by(BMIRecord.recorded_on.desc(), BMIRecord.created_at.desc())
            .all()
        )

        return render_template(
            "history.html",
            user=user,
            meal_logs=meal_logs,
            bmi_records=bmi_records,
        )
