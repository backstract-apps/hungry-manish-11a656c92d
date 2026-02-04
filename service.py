from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_food_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def post_food_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostFoodItems,
):
    name: str = raw_data.name
    calories: Union[int, float] = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "carbs_g": carbs_g,
        "calories": calories,
        "protein_g": protein_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    # db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFoodItemsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    calories: Union[int, float] = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "carbs_g": carbs_g,
            "calories": calories,
            "protein_g": protein_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()

        # db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    weight_kg: float = raw_data.weight_kg
    height_cm: float = raw_data.height_cm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_diet_goals(
    request: Request,
    db: Session,
    raw_data: schemas.PostDietGoals,
):
    user_id: Union[int, float] = raw_data.user_id
    target_calories: Union[int, float] = raw_data.target_calories
    target_protein_g: Union[int, float] = raw_data.target_protein_g
    target_carbs_g: Union[int, float] = raw_data.target_carbs_g
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "user_id": user_id,
        "is_active": is_active,
        "target_carbs_g": target_carbs_g,
        "target_calories": target_calories,
        "target_protein_g": target_protein_g,
    }
    new_diet_goals = models.DietGoals(**record_to_be_added)
    db.add(new_diet_goals)
    db.commit()
    # db.refresh(new_diet_goals)
    diet_goals_inserted_record = new_diet_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"diet_goals_inserted_record": diet_goals_inserted_record},
    }
    return res


async def delete_diet_goals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DietGoals)
    query = query.filter(and_(models.DietGoals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        diet_goals_deleted = record_to_delete.to_dict()
    else:
        diet_goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"diet_goals_deleted": diet_goals_deleted},
    }
    return res


async def get_meal_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    meal_logs_one = query.first()

    meal_logs_one = (
        (
            meal_logs_one.to_dict()
            if hasattr(meal_logs_one, "to_dict")
            else vars(meal_logs_one)
        )
        if meal_logs_one
        else meal_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_one": meal_logs_one},
    }
    return res


async def post_meal_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostMealLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    food_item_id: Union[int, float] = raw_data.food_item_id
    meal_type: str = raw_data.meal_type
    quantity_grams: float = raw_data.quantity_grams
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "food_item_id": food_item_id,
        "logged_at_dt": logged_at_dt,
        "quantity_grams": quantity_grams,
    }
    new_meal_logs = models.MealLogs(**record_to_be_added)
    db.add(new_meal_logs)
    db.commit()
    # db.refresh(new_meal_logs)
    meal_logs_inserted_record = new_meal_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_inserted_record": meal_logs_inserted_record},
    }
    return res


async def put_meal_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMealLogsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    food_item_id: Union[int, float] = raw_data.food_item_id
    meal_type: str = raw_data.meal_type
    quantity_grams: float = raw_data.quantity_grams
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))
    meal_logs_edited_record = query.first()

    if meal_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "food_item_id": food_item_id,
            "logged_at_dt": logged_at_dt,
            "quantity_grams": quantity_grams,
        }.items():
            setattr(meal_logs_edited_record, key, value)

        db.commit()

        # db.refresh(meal_logs_edited_record)

        meal_logs_edited_record = (
            meal_logs_edited_record.to_dict()
            if hasattr(meal_logs_edited_record, "to_dict")
            else vars(meal_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_edited_record": meal_logs_edited_record},
    }
    return res


async def delete_meal_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_logs_deleted = record_to_delete.to_dict()
    else:
        meal_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_deleted": meal_logs_deleted},
    }
    return res


async def get_food_items(request: Request, db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_meal_logs(request: Request, db: Session):

    query = db.query(models.MealLogs)

    meal_logs_all = query.all()
    meal_logs_all = (
        [new_data.to_dict() for new_data in meal_logs_all]
        if meal_logs_all
        else meal_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_all": meal_logs_all},
    }
    return res


async def get_diet_goals(request: Request, db: Session):

    query = db.query(models.DietGoals)

    diet_goals_all = query.all()
    diet_goals_all = (
        [new_data.to_dict() for new_data in diet_goals_all]
        if diet_goals_all
        else diet_goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"diet_goals_all": diet_goals_all},
    }
    return res


async def get_diet_goals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DietGoals)
    query = query.filter(and_(models.DietGoals.id == id))

    diet_goals_one = query.first()

    diet_goals_one = (
        (
            diet_goals_one.to_dict()
            if hasattr(diet_goals_one, "to_dict")
            else vars(diet_goals_one)
        )
        if diet_goals_one
        else diet_goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"diet_goals_one": diet_goals_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    weight_kg: float = raw_data.weight_kg
    height_cm: float = raw_data.height_cm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_diet_goals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDietGoalsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    target_calories: Union[int, float] = raw_data.target_calories
    target_protein_g: Union[int, float] = raw_data.target_protein_g
    target_carbs_g: Union[int, float] = raw_data.target_carbs_g
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.DietGoals)
    query = query.filter(and_(models.DietGoals.id == id))
    diet_goals_edited_record = query.first()

    if diet_goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "target_carbs_g": target_carbs_g,
            "target_calories": target_calories,
            "target_protein_g": target_protein_g,
        }.items():
            setattr(diet_goals_edited_record, key, value)

        db.commit()

        # db.refresh(diet_goals_edited_record)

        diet_goals_edited_record = (
            diet_goals_edited_record.to_dict()
            if hasattr(diet_goals_edited_record, "to_dict")
            else vars(diet_goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"diet_goals_edited_record": diet_goals_edited_record},
    }
    return res
