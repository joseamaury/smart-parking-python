# Smart Parking Management System

A Python-based command-line application designed to simulate the daily operations of a private parking facility in Dublin, Ireland.

This project is being developed as part of my Python learning journey, focusing on practical programming skills, modular development, and real-world problem-solving.

## Project Status

## Project Status

**Feature Complete — Preparing for v1.0.0**

All core parking management features have been implemented
and tested. The project is currently undergoing final
documentation and release preparation.

## Current Features

- Vehicle registration using license plates
- Automatic parking ticket generation
- Parking capacity management (30 spaces)
- Parking duration and fee calculation
- Hourly parking rate of €4.00
- Automatic rounding up to the next full hour
- Simulated parking payments
- Payment status tracking (PAID / UNPAID)
- Vehicle exit validation
- Parking space release after vehicle exit
- List of currently parked vehicles
- Input validation and basic error handling
- UTC timestamps for parking operations
- Persistent data storage using JSON
- Automatic data loading on application startup
- Sequential ticket IDs preserved across application sessions
- Automatic saving after vehicle entry, payment, and exit
- Datetime serialization and deserialization
- Storage error handling and invalid JSON detection
- Atomic file replacement to reduce data corruption risks
- Persistent history of completed parking sessions
- Daily parking statistics and operational reports
- Real-time parking occupancy rate calculation
- Daily vehicle entry and exit tracking
- Daily payment and revenue tracking
- CSV export of daily parking statistics
- Automatic report directory creation
- Backward compatibility with previous JSON data structures
- CSV export error handling
- Automated unit testing using Python's unittest framework
- Automated validation of parking pricing rules

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub
- Python standard library

## Application Preview

### Main Menu

![Main Menu](screenshots/main-menu.png)

Interactive command-line interface for managing parking operations.

### Vehicle Registration

![Vehicle Registration](screenshots/vehicle-entry.png)

Vehicle registration with a unique sequential parking ticket and UTC timestamp.

### Payment Processing

![Payment Receipt](screenshots/payment-receipt.png)

Simulated payment processing with automatic parking fee calculation and receipt generation.

### Daily Report

![Daily Report](screenshots/daily-report.png)

Daily operational statistics, parking occupancy, vehicle activity and revenue tracking.

### Automated Unit Tests

![Unit Tests](screenshots/unit-tests.png)

Automated pricing tests covering standard fees, hourly rounding and invalid parking durations.

## Project Structure

```text
smart-parking-python/
├── data/          # Automatically generated runtime data
├── reports/       # Automatically generated CSV reports
├── screenshots/   # Application screenshots
├── tests/
│   └── test_pricing.py  # Automated pricing tests
├── main.py        # Main application and interactive menu
├── parking.py     # Vehicle and parking management
├── pricing.py     # Parking fee calculations
├── payments.py    # Simulated payment processing
├── storage.py     # JSON persistence and storage operations
├── reports.py     # Daily statistics and CSV export
├── README.md      # Project documentation
└── .gitignore     # Git exclusions
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/joseamaury/smart-parking-python.git
```

2. Navigate to the project directory:

```bash
cd smart-parking-python
```

3. Run the application:

```bash
python main.py
```

Python 3 is required. No external packages are currently needed.

### Running Automated Tests

The project includes automated unit tests using Python's built-in unittest framework.

```bash
python -m unittest discover -s tests -v
```

No additional dependencies are required.

## Parking Rules

- Maximum parking capacity: 30 vehicles.
- Parking fee: €4.00 per hour.
- Partial hours are rounded up to a full hour.
- Each registered vehicle receives a ticket.
- Payments are simulated; no real financial transactions are processed.
- Vehicles must have a PAID status before leaving.
- Parking spaces become available again after vehicle exit.

## Potential Future Enhancements

- Application logging
- Expanded automated test coverage
- Type annotations
- Database integration
- Graphical user interface (GUI)


## Current Limitations

- Payments are simulated and do not connect to a payment provider.
- The application is designed for single-instance execution.
- Automated test coverage is currently limited to core pricing rules.
- Historical records are only available from the introduction
  of the parking history feature.
- Daily vehicle statistics represent parking sessions,
  not unique vehicles.
- CSV reports contain aggregated daily statistics rather
  than individual transaction records.
- CSV export may fail if the destination file is locked
  by another application.
- Atomic JSON file replacement reduces corruption risks
  but does not guarantee protection against all storage failures.


## Data Persistence

Parking records are automatically stored in a local JSON file.

The application preserves:

- Currently parked vehicles
- Sequential ticket numbers
- Entry timestamps
- Payment status
- Payment timestamps and amounts
- Completed parking sessions
- Vehicle exit timestamps
- Historical payment records

Data is automatically restored when the application starts.

Atomic file replacement is used to reduce the risk of data
corruption during write operations.

Runtime data files are excluded from version control.


## Daily Reports and CSV Export

The application provides daily operational and financial
statistics based on active and completed parking sessions.

Available metrics include:

- Total parking capacity
- Currently parked vehicles
- Available parking spaces
- Current occupancy rate
- Parking sessions started today
- Parking sessions completed today
- Payments processed today
- Total daily revenue

All daily statistics are calculated using UTC timestamps.

Reports can be exported to CSV files for further analysis
using tools such as Microsoft Excel, Power BI, or Pandas.

Exported reports are automatically stored in the `reports/`
directory using the following naming convention:

`daily_report_YYYY-MM-DD.csv`

Exporting a report again on the same date replaces the
previous daily report.

Generated reports are excluded from version control.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author

**José Amaury Machado Junior**

- GitHub: [joseamaury](https://github.com/joseamaury)
- LinkedIn: [joseamaury](https://www.linkedin.com/in/joseamaury/)

This project is part of my professional development and transition into the technology industry.