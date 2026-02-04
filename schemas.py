from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    weight_kg: Optional[float]=None
    height_cm: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DietGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_protein_g: Optional[Union[int, float]]=None
    target_carbs_g: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None


class ReadDietGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_protein_g: Optional[Union[int, float]]=None
    target_carbs_g: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity_grams: Optional[float]=None
    logged_at_dt: Optional[Any]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity_grams: Optional[float]=None
    logged_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDietGoals(BaseModel):
    user_id: Optional[Any]=None
    target_calories: Optional[Any]=None
    target_protein_g: Optional[Any]=None
    target_carbs_g: Optional[Any]=None
    is_active: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Any]=None
    food_item_id: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_grams: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    food_item_id: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_grams: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    weight_kg: Optional[Any]=None
    height_cm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDietGoalsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    target_calories: Optional[Any]=None
    target_protein_g: Optional[Any]=None
    target_carbs_g: Optional[Any]=None
    is_active: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDietGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_diet_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDietGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_diet_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
