from app.database import expense_collection
from app.schemas import ExpenseCreate
from bson import ObjectId
from datetime import datetime

def create_expense(data):
    expense_dict = data.dict()
    if expense_dict.get("date"):
        expense_dict["date"] = datetime.combine(expense_dict["date"], datetime.min.time())
    result = expense_collection.insert_one(expense_dict)
    return str(result.inserted_id)

def get_all_expenses():
    return [serialize_expense(exp) for exp in expense_collection.find()]

def serialize_expense(expense) -> dict:
    return {
        "id": str(expense["_id"]),
        "title": expense["title"],
        "amount": expense["amount"],
        "category": expense["category"],
        "date": expense["date"],
        "description": expense.get("description")
    }

def update_expense(expense_id: str, data):
    updated_data = {k: v for k, v in data.dict().items() if v is not None}
    if updated_data.get("date"):
        updated_data["date"] = datetime.combine(updated_data["date"], datetime.min.time())
    result = expense_collection.update_one(
        {"_id": ObjectId(expense_id)},
        {"$set": updated_data}
    )
    return result.modified_count

def delete_expense(expense_id: str):
    result = expense_collection.delete_one(
        {"_id": ObjectId(expense_id)}
    )
    return result.deleted_count

def get_expenses_by_category(category: str):
    return [
        serialize_expense(exp)
        for exp in expense_collection.find({"category": category})
    ]

def total_by_category():
    pipeline = [
        {
            "$group": {
                "_id": "$category",
                "total_amount": {"$sum": "$amount"}
            }
        }
    ]

    result = expense_collection.aggregate(pipeline)

    return [
        {"category": item["_id"], "total": item["total_amount"]}
        for item in result
    ]