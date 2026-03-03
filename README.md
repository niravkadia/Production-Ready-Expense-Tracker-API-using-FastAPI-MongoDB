# Expense Tracker API

A modern, high-performance Expense Tracker API built with **FastAPI** and **MongoDB**. This application provides a full suite of features to manage personal expenses, including CRUD operations, category-based filtering, and expense summaries.

## 🚀 Features

- **Full CRUD Operations**: Create, Read, Update, and Delete expenses.
- **Categorization**: Group expenses by category for better organization.
- **Dynamic Summaries**: Get total spending breakdowns by category.
- **FastAPI Powered**: Native support for asynchronous operations and automatic documentation.
- **MongoDB Integration**: Flexible document-based storage using Pymongo.

## 🛠️ Tech Stack

- **Backend**: FastAPI
- **Database**: MongoDB
- **Data Validation**: Pydantic
- **ORM/Driver**: Pymongo

## 📋 Prerequisites

- Python 3.8+
- MongoDB installed and running locally on `mongodb://localhost:27017`
- A virtual environment (recommended)

## 🔧 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Expense_tracker_mongo
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure MongoDB is running**:
   Make sure your local MongoDB instance is active on port 27017.

## 🏃 Running the Application

Start the development server with Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## 📖 API Documentation

FastAPI provides interactive documentation out of the box:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 📡 API Endpoints

### Expenses

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/expenses` | Add a new expense |
| `GET` | `/expenses` | List all expenses |
| `PUT` | `/expenses/{id}` | Update an existing expense |
| `DELETE` | `/expenses/{id}` | Remove an expense |
| `GET` | `/expenses/category/{category}` | Filter expenses by category |
| `GET` | `/expenses/summary/category` | Get spending summary by category |

### Data Model (Expense)

```json
{
  "title": "Grocery Shopping",
  "amount": 50.75,
  "category": "Food",
  "date": "2024-03-20",
  "description": "Weekly groceries at Walmart"
}
```

## 📂 Project Structure

```text
Expense_tracker_mongo/
├── app/
│   ├── routes/          # API Route handlers
│   ├── crud.py          # Database operations
│   ├── database.py      # MongoDB connection
│   ├── main.py          # FastAPI application entry point
│   ├── models.py        # Database models
│   └── schemas.py       # Pydantic data schemas
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## 📝 License

This project is licensed under the MIT License.
