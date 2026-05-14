from datetime import datetime, date

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    height_cm = db.Column(db.Float, nullable=True)
    weight_kg = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    meal_logs = db.relationship("MealLog", backref="user", lazy=True)
    bmi_records = db.relationship("BMIRecord", backref="user", lazy=True)


class MealLog(db.Model):
    __tablename__ = "meal_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    meal_type = db.Column(db.String(50), nullable=False)
    food_item = db.Column(db.String(120), nullable=False)
    calories = db.Column(db.Integer, nullable=False)
    meal_date = db.Column(db.Date, default=date.today, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class BMIRecord(db.Model):
    __tablename__ = "bmi_records"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    bmi_value = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(40), nullable=False)
    recorded_on = db.Column(db.Date, default=date.today, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
