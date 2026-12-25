from flask import Flask, render_template, redirect, request
from config.db import select, select_one, execute
from calc import Calc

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
        datetime = request.form.get("datetime")
        quantity = request.form.get("quantity")
        unit = request.form.get("unit")
        unit_price = request.form.get("unit_price")
        amount = request.form.get("amount")

        if quantity and unit_price:
            amount = float(quantity) * float(unit_price)

        # Insert the new record into the database
        execute(
            "INSERT INTO cost_records (name, category, datetime, quantity, unit, unit_price, amount) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (name, category, datetime, quantity, unit, unit_price, amount)
        )

        return redirect("/dashboard")

    return render_template("new_record.html")


@app.route("/dashboard/<int:record_id>/edit", methods=["GET", "POST"])
def edit_record(record_id):
    if request.method == "POST":
        name = request.form.get("name")
        category = request.form.get("category")
        datetime = request.form.get("datetime")
        quantity = request.form.get("quantity")
        unit = request.form.get("unit")
        unit_price = request.form.get("unit_price")
        amount = request.form.get("amount")

        if quantity and unit_price:
            amount = float(quantity) * float(unit_price)

        # Update the record in the database
        execute(
            "UPDATE cost_records SET name=?, category=?, datetime=?, quantity=?, unit=?, unit_price=?, amount=? WHERE id=?",
            (name, category, datetime, quantity, unit, unit_price, amount, record_id)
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

# 払い出し単価計算
@app.route("/calculate/unit_price", methods=["GET"])
def calculate_unit_price():
    date = request.args.get("date")
    m = date.split("-")[1] if date else None
    y = date.split("-")[0] if date else None

    if date:
        rows = select("SELECT * FROM cost_records WHERE (category = '直接材料費（受入）' OR category = '直接材料費（払出）') AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?", (y, m))
        try:
            calc = Calc(year=y, month=m)
            calc_result = calc.calculate_unit_price()
            return render_template("calculate_unit_price.html", rows=rows, year=y, month=m, calc_results=calc_result)
        except Exception as e:
            return render_template("calculate_unit_price.html", rows=rows, year=y, month=m, calc_results="ValueError")
    else:
        return render_template("calculate_unit_price.html", rows=[], year=None, month=None, calc_results=None)

# エラー処理
@app.errorhandler(400)
@app.errorhandler(404)
@app.errorhandler(405)
@app.errorhandler(500)
def handle_error(error):
    return render_template("error.html", code=error.code), error.code



if __name__ == "__main__":
    app.run(debug=True)


