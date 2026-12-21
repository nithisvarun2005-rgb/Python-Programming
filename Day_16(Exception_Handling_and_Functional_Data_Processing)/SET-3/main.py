import csv
from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean


# 1. CUSTOM DATA QUALITY EXCEPTION

class DataQualityError(Exception):
    pass

# 2. READ AND VALIDATE SALES DATA

def load_sales(filename):

    valid_sales = []
    errors = []

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):

            try:
                if not row["price"]:
                    raise DataQualityError(
                        "Price is missing"
                    )

                price = float(row["price"])
                quantity = int(row["quantity"])

                if price <= 0:
                    raise DataQualityError(
                        "Price must be positive"
                    )

                if quantity <= 0:
                    raise DataQualityError(
                        "Quantity must be positive"
                    )

                sale = {
                    "order_id": int(row["order_id"]),
                    "customer": row["customer"],
                    "category": row["category"],
                    "product": row["product"],
                    "price": price,
                    "quantity": quantity,
                    "order_date": row["order_date"],
                    "month": row["order_date"][:7],
                    "region": row["region"],
                    "city": row["city"],
                    "revenue": price * quantity
                }

                valid_sales.append(sale)

            except (DataQualityError, ValueError) as error:

                errors.append({
                    "row": row_number,
                    "order_id": row.get("order_id", "Unknown"),
                    "error": str(error)
                })

                print(
                    f"Data quality issue at row {row_number}: {error}"
                )

    return valid_sales, errors

# 3. REVENUE PER CATEGORY
# USING DICTIONARY COMPREHENSION

def revenue_per_category(sales):

    categories = {
        sale["category"] for sale in sales
    }

    revenue = {
        category: sum(
            sale["revenue"]
            for sale in sales
            if sale["category"] == category
        )
        for category in categories
    }

    return revenue

# 4. TOP-N CUSTOMERS
# USING COUNTER

def top_n_customers(sales, n=5):

    customer_revenue = Counter()

    for sale in sales:
        customer_revenue[sale["customer"]] += sale["revenue"]

    return customer_revenue.most_common(n)


# 5. PARTITION HIGH AND LOW VALUE ORDERS
# USING COMPREHENSIONS

def partition_orders(sales, threshold=10000):

    high_value_orders = [
        sale for sale in sales
        if sale["revenue"] >= threshold
    ]

    low_value_orders = [
        sale for sale in sales
        if sale["revenue"] < threshold
    ]

    return high_value_orders, low_value_orders


# 6. MONTH-WISE SALES
# USING GENERATOR EXPRESSION AND GROUPBY

def month_wise_sales(sales):

    sorted_sales = sorted(
        sales,
        key=lambda sale: sale["month"]
    )

    monthly_revenue = {}

    for month, records in groupby(
        sorted_sales,
        key=lambda sale: sale["month"]
    ):

        monthly_revenue[month] = sum(
            record["revenue"] for record in records
        )

    return monthly_revenue


# 7. REPEAT CUSTOMERS
# USING COUNTER

def repeat_customers(sales):

    customer_orders = Counter(
        sale["customer"] for sale in sales
    )

    repeat = {
        customer: count
        for customer, count in customer_orders.items()
        if count > 1
    }

    return repeat


# 8. AVERAGE BASKET ORDER VALUE
# USING STATISTICS.MEAN

def average_basket_order(sales):

    order_totals = defaultdict(float)

    for sale in sales:
        order_totals[sale["order_id"]] += sale["revenue"]

    if not order_totals:
        return 0

    return mean(order_totals.values())

# 9. MULTI-LEVEL GROUPING
# REGION -> CITY -> REVENUE

def region_city_sales(sales):

    grouped_sales = defaultdict(
        lambda: defaultdict(list)
    )

    for sale in sales:
        grouped_sales[sale["region"]][sale["city"]].append(
            sale["revenue"]
        )

    result = {
        region: {
            city: sum(revenues)
            for city, revenues in cities.items()
        }
        for region, cities in grouped_sales.items()
    }

    return result

# 10. GENERATE PYTHON RESULTS REPORT

def save_results(
    filename,
    sales,
    errors,
    category_revenue,
    top_customers,
    high_orders,
    low_orders,
    monthly_sales,
    repeat,
    average_basket,
    region_city
):

    with open(filename, "w", encoding="utf-8") as file:

        file.write("SALES ANALYTICS REPORT\n")
        file.write("=" * 60 + "\n")

        file.write("\n1. REVENUE PER CATEGORY\n")

        for category, revenue in sorted(category_revenue.items()):
            file.write(
                f"{category}: Rs. {revenue:.2f}\n"
            )

        file.write("\n2. TOP 5 CUSTOMERS\n")

        for customer, revenue in top_customers:
            file.write(
                f"{customer}: Rs. {revenue:.2f}\n"
            )

        file.write("\n3. HIGH VALUE ORDERS\n")

        for sale in high_orders:
            file.write(
                f"Order {sale['order_id']}: "
                f"Rs. {sale['revenue']:.2f}\n"
            )

        file.write("\n4. LOW VALUE ORDERS\n")

        for sale in low_orders:
            file.write(
                f"Order {sale['order_id']}: "
                f"Rs. {sale['revenue']:.2f}\n"
            )

        file.write("\n5. MONTH-WISE SALES\n")

        for month, revenue in monthly_sales.items():
            file.write(
                f"{month}: Rs. {revenue:.2f}\n"
            )

        file.write("\n6. REPEAT CUSTOMERS\n")

        for customer, count in sorted(repeat.items()):
            file.write(
                f"{customer}: {count} orders\n"
            )

        file.write(
            f"\n7. AVERAGE BASKET ORDER VALUE: "
            f"Rs. {average_basket:.2f}\n"
        )

        file.write("\n8. REGION AND CITY SALES\n")

        for region, cities in region_city.items():

            file.write(f"\n{region}\n")

            for city, revenue in cities.items():
                file.write(
                    f"  {city}: Rs. {revenue:.2f}\n"
                )

        file.write("\n9. DATA QUALITY ERRORS\n")

        for error in errors:
            file.write(
                f"Row {error['row']} | "
                f"Order {error['order_id']} | "
                f"{error['error']}\n"
            )

        file.write("\n10. PROCESSING SUMMARY\n")
        file.write(f"Valid records: {len(sales)}\n")
        file.write(f"Rejected records: {len(errors)}\n")


# 11. MAIN FUNCTION

def main():

    print("=" * 65)
    print("SALES ANALYTICS AND SQL RECONCILIATION")
    print("=" * 65)

    sales, errors = load_sales("sales.csv")

    print("\n--- DATA QUALITY SUMMARY ---")
    print("Total records:", len(sales) + len(errors))
    print("Valid records:", len(sales))
    print("Rejected records:", len(errors))

    # 1. Revenue per category

    print("\n--- 1. REVENUE PER CATEGORY ---")

    category_revenue = revenue_per_category(sales)

    for category, revenue in sorted(category_revenue.items()):
        print(f"{category}: Rs. {revenue:.2f}")

    # 2. Top customers

    print("\n--- 2. TOP 5 CUSTOMERS ---")

    top_customers = top_n_customers(sales, 5)

    for customer, revenue in top_customers:
        print(f"{customer}: Rs. {revenue:.2f}")

    # 3. High and low value orders

    print("\n--- 3. HIGH AND LOW VALUE ORDERS ---")

    high_orders, low_orders = partition_orders(
        sales, 10000
    )

    print("High value orders:", len(high_orders))
    print("Low value orders:", len(low_orders))

    # 4. Month-wise sales

    print("\n--- 4. MONTH-WISE SALES ---")

    monthly_sales = month_wise_sales(sales)

    for month, revenue in monthly_sales.items():
        print(f"{month}: Rs. {revenue:.2f}")

    # 5. Repeat customers

    print("\n--- 5. REPEAT CUSTOMERS ---")

    repeat = repeat_customers(sales)

    for customer, count in sorted(repeat.items()):
        print(f"{customer}: {count} orders")

    # 6. Average basket order value

    print("\n--- 6. AVERAGE BASKET ORDER VALUE ---")

    average_basket = average_basket_order(sales)

    print(f"Rs. {average_basket:.2f}")

    # 7. Multi-level grouping

    print("\n--- 7. REGION AND CITY SALES ---")

    region_city = region_city_sales(sales)

    for region, cities in region_city.items():

        print("\nRegion:", region)

        for city, revenue in cities.items():
            print(f"  {city}: Rs. {revenue:.2f}")

    # 8. Save results

    save_results(
        "python_results.txt",
        sales,
        errors,
        category_revenue,
        top_customers,
        high_orders,
        low_orders,
        monthly_sales,
        repeat,
        average_basket,
        region_city
    )

    print("\nPython results saved to python_results.txt")

    print("\nSales analytics completed successfully.")


if __name__ == "__main__":
    main()

