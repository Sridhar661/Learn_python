
trucks = [
    {"truck_id": "TR001", "distance": 250, "fuel_cost": 3000, "toll": 450, "driver_allowance": 500},
    {"truck_id": "TR002", "distance": 180, "fuel_cost": 2200, "toll": 300, "driver_allowance": 400},
    {"truck_id": "TR003", "distance": 400, "fuel_cost": 5000, "toll": 700, "driver_allowance": 600},
    {"truck_id": "TR004", "distance": 150, "fuel_cost": 1800, "toll": 200, "driver_allowance": 350},
    {"truck_id": "TR005", "distance": 320, "fuel_cost": 4200, "toll": 600, "driver_allowance": 550}
]


# Calculate expenses for each truck
def calculate_expenses(truck):

    distance = truck.get("distance", 0)

    if distance <= 0:
        raise ValueError(f"Invalid distance for {truck.get('truck_id')}")

    total_expense = (
        truck.get("fuel_cost", 0)
        + truck.get("toll", 0)
        + truck.get("driver_allowance", 0)
    )

    cost_per_km = total_expense / distance

    return {
        "truck_id": truck.get("truck_id", "UNKNOWN"),
        "total_expense": total_expense,
        "cost_per_km": cost_per_km
    }


# Generate fleet report
def generate_report(trucks):

    results = []

    for truck in trucks:
        try:
            result = calculate_expenses(truck)
            results.append(result)

        except (ValueError, TypeError) as error:
            print(f"Skipping truck: {error}")

    if not results:
        print("No valid truck data available.")
        return

    # Find highest expense truck
    highest_expense = max(results, key=lambda x: x["total_expense"])

    # Find lowest cost per km
    lowest_cost = min(results, key=lambda x: x["cost_per_km"])

    # Calculate total fleet expense
    fleet_expense = sum(item["total_expense"] for item in results)

    # Sort trucks by expense
    sorted_trucks = sorted(
        results,
        key=lambda x: x["total_expense"],
        reverse=True
    )

    # Display report
    print("\n========== FLEET EXPENSE REPORT ==========")

    for item in results:
        print(f"\nTruck ID: {item['truck_id']}")
        print(f"Total Expense: ₹{item['total_expense']}")
        print(f"Cost Per KM: ₹{item['cost_per_km']:.2f}")

    print("\n---------- SUMMARY ----------")

    print(
        f"Highest Expense Truck: "
        f"{highest_expense['truck_id']}"
    )

    print(
        f"Lowest Cost Per KM Truck: "
        f"{lowest_cost['truck_id']}"
    )

    print(f"Total Fleet Expense: ₹{fleet_expense}")

    print("\n---------- EXPENSE RANKING ----------")

    for item in sorted_trucks:
        print(
            f"{item['truck_id']} : "
            f"₹{item['total_expense']}"
        )

    print("==========================================")


# Execute program
generate_report(trucks)
