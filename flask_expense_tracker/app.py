from flask import Flask, render_template, request, redirect, url_for
from database import init_db
from logic import get_dashboard_data, set_budget, add_expense, delete_expense

app = Flask(__name__)

# التأكد من جاهزية قاعدة البيانات عند تشغيل السيرفر
init_db()


# 1. الصفحة الرئيسية: بتجيب البيانات من logic.py وبتبعتها لصفحة HTML
@app.route("/", methods=["GET"])
def index():
    data = get_dashboard_data()
    return render_template("index.html", data=data)


# 2. مسار تحديث الميزانية الشهرية
@app.route("/set-budget", methods=["POST"])
def update_budget():
    amount = request.form.get("monthly_limit", type=float)
    if amount is not None and amount >= 0:
        set_budget(amount)
    return redirect(url_for("index"))


# 3. مسار إضافة مصروف جديد
@app.route("/add-expense", methods=["POST"])
def create_expense():
    amount = request.form.get("amount", type=float)
    category = request.form.get("category")
    description = request.form.get("description")

    if amount and amount > 0 and category:
        add_expense(amount, category, description)
    return redirect(url_for("index"))


# 4. مسار حذف مصروف معين حسب رقمه (ID)
@app.route("/delete/<int:expense_id>", methods=["POST"])
def remove_expense(expense_id):
    delete_expense(expense_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    # debug=True بتخلي السيرفر يحدث حاله تلقائياً كل ما تعدلي الكود
    app.run(debug=True)
