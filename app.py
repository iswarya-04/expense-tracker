
from flask import Flask, request, redirect

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name")
        amount = request.form.get("amount")

        if name and amount:
            expenses.append({
                "name": name,
                "amount": float(amount)
            })

        return redirect("/")

    total = sum(item["amount"] for item in expenses)
    count = len(expenses)

    items = "".join(
        f"<li>{item['name']} - Rs. {item['amount']}</li>"
        for item in expenses
    )

    return f"""
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>
    <body style="font-family:Arial; margin:40px">

        <h1>My Expense Tracker</h1>
        <p>Welcome! Track your daily expenses easily.</p>

        <form method="post">
            <input name="name" placeholder="Expense Name" required>
            <input name="amount" type="number" step="0.01"
            placeholder="Amount" required>
            <button type="submit">Add Expense</button>
        </form>

        <h2>My Expenses</h2>
        <p>Total Number of Expenses: {count}</p>
        <ul>{items}</ul>

        <h2>Total Expense: Rs. {total:.2f}</h2>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
