import numpy as np
from operationclass import CompanyAnalytics

FILE_PATH = "company.txt"


def load_data(file_path):
    data = []

    with open(file_path, "r") as file:
        for line in file:
            row = list(map(int, line.strip().split(",")))
            data.append(np.array(row))

    return np.array(data, dtype=object)


def total_products(data):
    totals = []

    for row in data:
        totals.append(np.sum(row))

    return totals


def best_company(data):
    totals = total_products(data)

    index = np.argmax(totals)

    print("\n========== BEST COMPANY ==========")
    print(f"Company {index+1}")
    print(f"Total Products : {totals[index]}")


def worst_company(data):
    totals = total_products(data)

    index = np.argmin(totals)

    print("\n========== WORST COMPANY ==========")
    print(f"Company {index+1}")
    print(f"Total Products : {totals[index]}")


def company_statistics(data):

    print("\n========== COMPANY REPORT ==========")

    for i, company in enumerate(data):

        print(f"\nCompany {i+1}")

        print("Employees :", len(company))
        print("Total :", np.sum(company))
        print("Average :", round(np.mean(company),2))
        print("Median :", np.median(company))
        print("Maximum :", np.max(company))
        print("Minimum :", np.min(company))
        print("Std Dev :", round(np.std(company),2))


def overall_statistics(data):

    all_data = np.concatenate(data)

    print("\n========== OVERALL ==========")

    print("Employees :", len(all_data))
    print("Total Products :", np.sum(all_data))
    print("Average :", round(np.mean(all_data),2))
    print("Median :", np.median(all_data))
    print("Maximum :", np.max(all_data))
    print("Minimum :", np.min(all_data))


def main():

    data = load_data(FILE_PATH)

    company = CompanyAnalytics(data[0])

    company.display()
    company.salary()
    company.employee_report()
    company.line_graph()
    company.bar_graph()

    best_company(data)
    worst_company(data)
    company_statistics(data)
    overall_statistics(data)


if __name__ == "__main__":
    main()