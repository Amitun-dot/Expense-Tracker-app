from datetime import datetime


class ExpenseTracker:

    def __init__(self):

        # Sample expenses
        self.expenses = [
            {"date": "2026-05-20", "amount": 120, "category": "food"},
            {"date": "2026-05-22", "amount": 250, "category": "travel"},
            {"date": "2026-05-25", "amount": 150, "category": "recharge"},
        ]

        self.budget = 1500

    def header(self):

        print("\n" + "=" * 60)
        print("💸 STUDENT SMART EXPENSE TRACKER 💸")
        print("=" * 60)

    def add_expense(self):

        print("\n➕ ADD NEW EXPENSE")

        date = input(
            "Enter Date (YYYY-MM-DD or Enter for Today): "
        ).strip()

        if not date:
            date = datetime.now().strftime("%Y-%m-%d")

        try:
            amount = float(
                input("Enter Amount ₹: ")
            )

            if amount <= 0:
                print("❌ Amount must be greater than 0")
                return

        except ValueError:
            print("❌ Invalid amount")
            return

        category = input(
            "Category (food/travel/recharge/other): "
        ).lower()

        if category not in [
            "food",
            "travel",
            "recharge",
            "other"
        ]:
            category = "other"

        self.expenses.append(
            {
                "date": date,
                "amount": amount,
                "category": category
            }
        )

        print("\n✅ Expense Added Successfully")

        self.check_budget()

    def view_expenses(self):

        print("\n📋 EXPENSE HISTORY")

        if not self.expenses:
            print("No expenses available.")
            return

        print("-" * 60)
        print(
            f"{'DATE':<15}"
            f"{'AMOUNT':<15}"
            f"{'CATEGORY':<15}"
        )
        print("-" * 60)

        for e in self.expenses:

            print(
                f"{e['date']:<15}"
                f"₹{e['amount']:<14.0f}"
                f"{e['category']:<15}"
            )

        print("-" * 60)

    def total_spent(self):

        total = sum(
            e["amount"]
            for e in self.expenses
        )

        print("\n💰 TOTAL AMOUNT SPENT")
        print(f"₹ {total:.2f}")

    def highest_category(self):

        if not self.expenses:
            print("No data available.")
            return

        category_sum = {}

        for e in self.expenses:

            category = e["category"]

            category_sum[category] = (
                category_sum.get(
                    category,
                    0
                )
                + e["amount"]
            )

        highest = max(
            category_sum,
            key=category_sum.get
        )

        print("\n🏆 HIGHEST SPENDING CATEGORY")

        print(
            f"{highest.upper()}"
            f" → ₹{category_sum[highest]:.2f}"
        )

    def set_budget(self):

        try:

            budget = float(
                input(
                    "\nEnter Monthly Budget ₹: "
                )
            )

            if budget <= 0:
                print("❌ Budget must be positive")
                return

            self.budget = budget

            print(
                "\n✅ Budget Updated"
            )

            self.check_budget()

        except ValueError:
            print("❌ Invalid Budget")

    def check_budget(self):

        if self.budget is not None:

            total = sum(
                e["amount"]
                for e in self.expenses
            )

            if total > self.budget:

                print(
                    "\n⚠ WARNING"
                )

                print(
                    f"Spent ₹{total:.0f} "
                    f"(Budget ₹{self.budget:.0f})"
                )

    def menu(self):

        while True:

            self.header()

            print("""
1 ➜ Add Expense
2 ➜ View Expenses
3 ➜ Total Amount Spent
4 ➜ Highest Spending Category
5 ➜ Set Monthly Budget
6 ➜ Exit
""")

            choice = input(
                "Choose Option: "
            )

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                self.total_spent()

            elif choice == "4":
                self.highest_category()

            elif choice == "5":
                self.set_budget()

            elif choice == "6":

                print(
                    "\n🎉 Thank You For Using Expense Tracker"
                )

                break

            else:

                print(
                    "\n❌ Invalid Choice"
                )


app = ExpenseTracker()
app.menu()