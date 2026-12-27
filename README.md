
# DevOps Automation Scripts

## Project Overview

This project contains two Python scripts developed to automate
system health monitoring and application availability checking
in a Linux environment.

## Technologies Used

- Python 3
- Ubuntu (WSL)
- psutil
- requests
- Git and GitHub

## 1. System Health Monitoring

The system health monitoring script checks the following metrics:

- CPU usage
- Memory usage
- Disk usage
- Number of running processes

The script displays an alert when a metric exceeds its
configured threshold.

### Thresholds

| Metric | Threshold |
|--------|-----------|
| CPU Usage | 80% |
| Memory Usage | 80% |
| Disk Usage | 85% |
| Running Processes | 300 |

### Normal System Health

![Normal System Health](screenshots/system-health-normal.png)

### Alert Testing

A separate demonstration script uses reduced thresholds
to verify that the alert conditions work correctly without
overloading the system.

![Alert Testing](screenshots/system-health-alerts.png)

## 2. Application Health Checker

This script accepts an application URL from the user and
checks its availability using an HTTP request.

- HTTP 200: Application is UP.
- Other HTTP status codes: Application is DOWN.
- Connection failure or timeout: Application is DOWN.

The request uses a timeout of 5 seconds.

### Application UP

![Application UP](screenshots/application-up.png)

### HTTP Error

![HTTP Error](screenshots/application-http-error.png)

### Connection Failure

![Connection Failure](screenshots/application-down.png)

## Project Structure

```text
devops-automation-scripts/
├── system_health_monitor.py
├── application_health_checker.py
├── requirements.txt
├── README.md
├── .gitignore
├── tests/
│   └── system_health_alert_test.py
└── screenshots/
```

## Installation and Setup

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

### System Health Monitoring

```bash
python system_health_monitor.py
```

### System Health Alert Testing

```bash
python tests/system_health_alert_test.py
```

### Application Health Checker

```bash
python application_health_checker.py
```

Enter the application URL when prompted.

## Testing

The scripts were tested in Ubuntu using WSL on Windows 11.

The following scenarios were verified:

- Normal system health monitoring
- Alert generation using reduced thresholds
- Successful HTTP response
- HTTP error response
- Application connection failure

## Conclusion

This project demonstrates basic DevOps automation using
Python for system monitoring, threshold-based alerts,
application health checking and exception handling.

## Author

Rahul K
