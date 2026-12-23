# Expense Tracker

## Project Description
Expense Tracker is a simple web application developed using Python and Flask. It helps users add daily expenses, view expense details, and calculate total expenses.

## Features
1. Add Expense
2. List Expenses
3. Calculate Total Expense
4. Display Total Number of Expenses

## Technologies Used
- Python
- Flask
- HTML
- Docker
- Git and GitHub

## How to Run

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Docker Commands

```bash
docker build -t expense-tracker:v2 .
docker run -d --name expense-app -p 5000:5000 expense-tracker:v2
```

## Docker Hub
ishu2104/expense-tracker:v2

## Author
Iswarya
