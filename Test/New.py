
distance = float(input("Enter distance (km): "))
fuel = float(input("Enter fuel consumed (litres): "))

if distance >= 0 and fuel > 0:
    efficiency = distance / fuel
    print("Fuel efficiency:", round(efficiency, 2), "km/l")
else:
    print("Invalid input")
