import os
import matplotlib.pyplot as plt

# Automatically create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)


def product_sales_chart(data):
    product_sales = data.groupby("Product")["Sales"].sum()

    plt.figure(figsize=(8, 5))
    product_sales.plot(kind="bar")

    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.tight_layout()

    os.makedirs("charts", exist_ok=True)
    plt.savefig("charts/product_sales.png")
    plt.close()


def monthly_sales_chart(data):
    monthly_sales = data.groupby("Month")["Sales"].sum()

    plt.figure(figsize=(8, 5))
    monthly_sales.plot(kind="line", marker="o")

    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.tight_layout()

    os.makedirs("charts", exist_ok=True)
    plt.savefig("charts/monthly_sales.png")
    plt.close()