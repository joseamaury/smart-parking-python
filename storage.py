
"""JSON storage operations for parking data."""

import json
from datetime import datetime
from pathlib import Path

# Project data directory
DATA_DIR = Path(__file__).resolve().parent / "data"

# File used to store parking records
DATA_FILE = DATA_DIR / "parking_data.json"

# Temporary file used for atomic writes
TEMP_FILE = DATA_FILE.with_suffix(".tmp")


def serialize_vehicle(vehicle):
    """Convert vehicle datetime objects into JSON-compatible strings."""

    serialized_vehicle = vehicle.copy()

    for field in ("entry_time", "payment_time", "exit_time"):
        if isinstance(serialized_vehicle.get(field), datetime):
            serialized_vehicle[field] = (
                serialized_vehicle[field].isoformat()
            )

    return serialized_vehicle


def deserialize_vehicle(vehicle):
    """Convert stored datetime strings back into datetime objects."""

    deserialized_vehicle = vehicle.copy()

    for field in ("entry_time", "payment_time", "exit_time"):
        if isinstance(deserialized_vehicle.get(field), str):
            deserialized_vehicle[field] = datetime.fromisoformat(
                deserialized_vehicle[field]
            )

    return deserialized_vehicle



def save_data(data):
    """Save parking data using atomic file replacement."""

    serialized_data = {
        "ticket_counter": data["ticket_counter"],
        "parked_vehicles": [
            serialize_vehicle(vehicle)
            for vehicle in data["parked_vehicles"]
        ],
        "parking_history": [
        serialize_vehicle(vehicle)
        for vehicle in data["parking_history"]
        ]
    }

    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        with open(TEMP_FILE, "w", encoding="utf-8") as file:
            json.dump(serialized_data, file, indent=4)

        TEMP_FILE.replace(DATA_FILE)

    except OSError as error:
        raise RuntimeError(
            "Error: Unable to save parking data."
        ) from error

    return "Parking data saved successfully."






def load_data():
    """Load parking data and handle storage errors."""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        data["parked_vehicles"] = [
            deserialize_vehicle(vehicle)
            for vehicle in data["parked_vehicles"]
        ]

        data["parking_history"] = [
            deserialize_vehicle(vehicle)
            for vehicle in data.get("parking_history", [])
        ]

        return data

    except FileNotFoundError:
        return {
            "ticket_counter": 0,
            "parked_vehicles": [],
            "parking_history": []
        }

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "Error: Parking data file contains invalid JSON."
        ) from error

    except PermissionError as error:
        raise RuntimeError(
            "Error: Permission denied when accessing parking data."
        ) from error

    except (KeyError, ValueError, TypeError) as error:
        raise RuntimeError(
            "Error: Invalid parking data structure."
        ) from error

    except OSError as error:
        raise RuntimeError(
            "Error: Unable to read parking data."
        ) from error


