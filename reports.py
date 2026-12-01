
"""Parking reports and statistical operations."""
import csv

from datetime import datetime, timezone
from pathlib import Path

from parking import (
    PARKING_CAPACITY,
    parked_vehicles,
    parking_history,
    get_available_spaces
)

# Directory for exported parking reports
REPORTS_DIR = Path(__file__).resolve().parent / "reports"

def get_daily_statistics():
    """Calculate daily parking and revenue statistics."""

    report_date = datetime.now(timezone.utc).date()

    all_sessions = parked_vehicles + parking_history

    vehicles_served = 0
    vehicles_exited = 0
    total_payments = 0
    daily_revenue = 0.0

    for vehicle in all_sessions:

        if vehicle["entry_time"].date() == report_date:
            vehicles_served += 1

        exit_time = vehicle.get("exit_time")

        if exit_time and exit_time.date() == report_date:
            vehicles_exited += 1

        payment_time = vehicle.get("payment_time")

        if (
            vehicle["payment_status"] == "PAID"
            and payment_time
            and payment_time.date() == report_date
        ):
            total_payments += 1
            daily_revenue += vehicle["amount_paid"]

    return {
        "report_date": report_date,
        "vehicles_served": vehicles_served,
        "vehicles_exited": vehicles_exited,
        "total_payments": total_payments,
        "daily_revenue": daily_revenue
    }



def generate_daily_report():
    """Generate a summary of daily parking operations."""

    statistics = get_daily_statistics()

    total_parked = len(parked_vehicles)
    available_spaces = get_available_spaces()

    occupancy_rate = (
        total_parked / PARKING_CAPACITY
    ) * 100

    return (
        "\n========== DAILY REPORT ==========\n"
        f"Report Date (UTC): "
        f"{statistics['report_date']:%d/%m/%Y}\n"

        "\n--- Parking Overview ---\n"
        f"Parking Capacity: {PARKING_CAPACITY}\n"
        f"Currently Parked: {total_parked}\n"
        f"Available Spaces: {available_spaces}\n"
        f"Occupancy Rate: {occupancy_rate:.2f}%\n"

        "\n--- Daily Statistics ---\n"
        f"Vehicles Served Today: "
        f"{statistics['vehicles_served']}\n"
        f"Vehicles Exited Today: "
        f"{statistics['vehicles_exited']}\n"
        f"Payments Today: "
        f"{statistics['total_payments']}\n"
        f"Daily Revenue: "
        f"€{statistics['daily_revenue']:.2f}\n"

        "=================================="
    )


def export_daily_report():
    """Export daily parking statistics to a CSV file."""

    statistics = get_daily_statistics()

    total_parked = len(parked_vehicles)
    available_spaces = get_available_spaces()

    occupancy_rate = (
        total_parked / PARKING_CAPACITY
    ) * 100

    report_data = {
        "report_date": statistics["report_date"].isoformat(),
        "parking_capacity": PARKING_CAPACITY,
        "currently_parked": total_parked,
        "available_spaces": available_spaces,
        "occupancy_rate": round(occupancy_rate, 2),
        "vehicles_served": statistics["vehicles_served"],
        "vehicles_exited": statistics["vehicles_exited"],
        "total_payments": statistics["total_payments"],
        "daily_revenue": round(statistics["daily_revenue"], 2)
    }

    file_name = (
        f"daily_report_{statistics['report_date']}.csv"
    )

    file_path = REPORTS_DIR / file_name

    try:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=list(report_data.keys())
            )

            writer.writeheader()
            writer.writerow(report_data)

    except OSError as error:
        return f"Error: Unable to export report. {error}"

    return f"Report exported successfully: {file_path}"
