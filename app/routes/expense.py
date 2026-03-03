from fastapi import APIRouter
from app.schemas import ExpenseCreate
from app.crud import (create_expense, get_all_expenses, update_expense, 
delete_expense, get_expenses_by_category , total_by_category)
from fastapi import HTTPException

router = APIRouter()

@router.post("/expenses")
def add_expense(expense: ExpenseCreate):
    expense_id = create_expense(expense)
    return {"message": "Expense created", "id": expense_id}

@router.get("/expenses")
def read_expenses():
    return get_all_expenses()

@router.put("/expenses/{expense_id}")
def update_expense_api(expense_id: str, expense: ExpenseCreate):
    updated = update_expense(expense_id, expense)
    if updated == 0:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense updated successfully"}

@router.delete("/expenses/{expense_id}")
def delete_expense_api(expense_id: str):
    deleted = delete_expense(expense_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense deleted successfully"}

@router.get("/expenses/category/{category}")
def filter_by_category(category: str):
    return get_expenses_by_category(category)

@router.get("/expenses/summary/category")
def category_summary():
    return total_by_category()