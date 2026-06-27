# ThreatWatch SIEM

## Cyber Threat Intelligence & Log Analysis System

ThreatWatch SIEM is a lightweight Security Information and Event Management (SIEM) application built using **Python Flask** and **SQLite**. It allows users to upload security log files, analyze suspicious activities, classify threats, and view security alerts through a simple web dashboard.

## Features

* Upload security log files
* Analyze logs automatically
* Detect common cyber threats
* Classify threats by severity (Critical, High, Medium, Low)
* Store logs using SQLite
* View alerts and threat information on a dashboard

## Technologies Used

* Python
* Flask
* SQLite
* HTML
* CSS
* Bootstrap
* JavaScript

## Project Structure

```
ThreatWatch-SIEM/
│
├── app.py
├── database.db
├── sample_logs.txt
│
├── templates/
│   ├── index.html
│   ├── upload.html
│   ├── alerts.html
│   └── threats.html
│
├── static/
│   └── style.css
│
└── uploads/
```

## Installation

1. Clone the repository.
2. Install Flask:

```bash
pip install flask
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and visit:

```
http://127.0.0.1:5000
```

## Author

**Priya Joshi**

Government Polytechnic Porbandar

GTU SBTP 2026
