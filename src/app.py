from flask import Flask, render_template, redirect, request
from config.db import select, select_one, execute

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return redirect("dashboard")

@app.route("/dashboard", methods=["GET"])
def dashboard():
    rows = select("SELECT * FROM cost_records", params=())

    return render_template("dashboard.html", rows=rows)

@app.route("/dashboard/new", methods=["GET", "POST"])
def new_record():
    if request.method == "POST":
        name = request.form.get("name")
        category = request.form.get("category")
        quantity = request.form.get("quantity")
        unit = request.form.get("unit")
        unit_price = request.form.get("unit_price")
        amount = request.form.get("amount")

        if quantity and unit_price:
            amount = float(quantity) * float(unit_price)

        # Insert the new record into the database
        execute(
            "INSERT INTO cost_records (name, category, quantity, unit, unit_price, amount) VALUES (?, ?, ?, ?, ?, ?)",
            (name, category, quantity, unit, unit_price, amount)
        )

        return redirect("/dashboard")

    return render_template("new_record.html")


@app.route("/dashboard/<int:record_id>/edit", methods=["GET", "POST"])
def edit_record(record_id):
    if request.method == "POST":
        name = request.form.get("name")
        category = request.form.get("category")
        quantity = request.form.get("quantity")
        unit = request.form.get("unit")
        unit_price = request.form.get("unit_price")
        amount = request.form.get("amount")

        if quantity and unit_price:
            amount = float(quantity) * float(unit_price)

        # Update the record in the database
        execute(
            "UPDATE cost_records SET name=?, category=?, quantity=?, unit=?, unit_price=?, amount=? WHERE id=?",
            (name, category, quantity, unit, unit_price, amount, record_id)
        )

        return redirect("/dashboard")

    # Fetch the existing record from the database
    record = select_one("SELECT * FROM cost_records WHERE id=?", (record_id,))
    if not record:
        return "Record not found", 404

    return render_template("edit_record.html", record=record)

@app.route("/dashboard/<int:record_id>/delete")
def delete_record(record_id):
    # Delete the record from the database
    execute("DELETE FROM cost_records WHERE id=?", (record_id,))
    return redirect("/dashboard")




if __name__ == "__main__":
    app.run(debug=True)


