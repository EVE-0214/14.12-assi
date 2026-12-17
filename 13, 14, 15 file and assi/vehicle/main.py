import csv
import json
import os
import re

import qrcode

def generate_qr(vehicle_name, vehicle_id):
    vehicle_name = vehicle_name.strip()
    vehicle_id = vehicle_id.strip()
    if not vehicle_name or not vehicle_id:
        print("Vehicle name and ID are required.")
        return

    qr_data = json.dumps(
        {"vehicle_name": vehicle_name, "vehicle_id": vehicle_id}
    )
    img = qrcode.make(qr_data)

    os.makedirs("qrcodes", exist_ok=True)
    filename = re.sub(r'[<>:"/\\|?*]', "_", vehicle_name).strip(" .")
    if not filename:
        filename = "vehicle"
    reserved_name = r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)"
    if re.match(reserved_name, filename, re.IGNORECASE):
        filename = f"_{filename}"

    img.save(os.path.join("qrcodes", f"{filename}.png"))

    with open("vehicles.txt", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([vehicle_name, vehicle_id])

    print("QR Code generated successfully!")


def check_vehicle(vehicle_id):
    try:
        with open("vehicles.txt", "r", newline="", encoding="utf-8") as file:
            vehicles = list(csv.reader(file))
    except FileNotFoundError:
        print("\nVehicle records file not found. Add a vehicle first.")
        return

    for line_number, data in enumerate(vehicles, start=1):
        if not data:
            continue

        if len(data) == 2:
            vehicle_name, saved_id = data
            license_number = ""
        elif len(data) == 3:
            vehicle_name, license_number, saved_id = data
        else:
            print(f"Invalid vehicle record on line {line_number}.")
            continue

        if saved_id.strip() == vehicle_id.strip():
            print("\nVehicle Found!")
            print("Vehicle Name:", vehicle_name)
            print("Vehicle ID:", saved_id)
            print("License Number:", license_number or "Not provided")
            return

    print("\nVehicle Not Found!")



def main():

    while True:
        print("\n===== VEHICLE CHECKING SYSTEM =====")
        print("1. Generate QR Code")
        print("2. Check Vehicle")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            vehicle_name = input("Enter Vehicle Name: ")
            vehicle_id = input("Enter Vehicle ID: ")
            generate_qr(vehicle_name, vehicle_id)

        elif choice == "2":
            vehicle_id = input("Enter Vehicle ID: ")
            check_vehicle(vehicle_id)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


main()