import numpy as np
import matplotlib.pyplot as plt


class CompanyAnalytics:

    def __init__(self, employee_data):
        if not isinstance(employee_data, np.ndarray):
            raise ValueError("Input must be a NumPy array")

        self.employee_data = employee_data
        self.price_per_product = 7

    def display(self):
        print("\n========== EMPLOYEE DATA ==========")
        print(self.employee_data)

    def salary(self):

        salary = self.employee_data * self.price_per_product

        print("\n========== SALARY REPORT ==========")

        for i in range(len(self.employee_data)):
            print(
                f"Employee {i+1} : "
                f"Products = {self.employee_data[i]} "
                f"Salary = ₹{salary[i]}"
            )

        print("\nTotal Salary Paid :", np.sum(salary))

    def employee_report(self):

        print("\n========== EMPLOYEE REPORT ==========")

        print("Highest Productivity :", np.max(self.employee_data))
        print("Lowest Productivity :", np.min(self.employee_data))
        print("Average :", round(np.mean(self.employee_data), 2))
        print("Median :", np.median(self.employee_data))
        print("Standard Deviation :", round(np.std(self.employee_data), 2))

        best = np.argmax(self.employee_data)
        worst = np.argmin(self.employee_data)

        print(f"Best Employee : Employee {best+1}")
        print(f"Worst Employee : Employee {worst+1}")

    def line_graph(self):

        x = np.arange(1, len(self.employee_data) + 1)

        plt.figure(figsize=(8,5))

        plt.plot(
            x,
            self.employee_data,
            marker="o",
            linewidth=2
        )

        plt.title("Employee Productivity")
        plt.xlabel("Employee Number")
        plt.ylabel("Products")
        plt.xticks(x)
        plt.grid(True)

        plt.show()

    def bar_graph(self):

        x = np.arange(1, len(self.employee_data) + 1)

        plt.figure(figsize=(8,5))

        plt.bar(
            x,
            self.employee_data
        )

        plt.title("Employee Productivity Bar Chart")
        plt.xlabel("Employee Number")
        plt.ylabel("Products")
        plt.xticks(x)

        plt.show()