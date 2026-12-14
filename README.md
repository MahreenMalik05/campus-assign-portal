# Campus Assignment Portal

## Project Description

The Campus Assignment Portal is a Flask-based web application that allows students to submit assignment details. The existing Midterm project is reused for implementing Continuous Integration through Jenkins.

## Features

- Student assignment submission
- Required-field validation
- HTTP/HTTPS submission URL validation
- Display of saved submissions
- Automated testing using pytest
- JSON test report generation and receiving

## Requirements

- Python 3
- Git
- Flask
- pytest
- Docker Desktop
- Jenkins Controller and Agent

## Setup Instructions

Clone the repository:

`git clone https://github.com/MahreenMalik05/campus-assign-portal.git`

Open the project directory:

`cd campus-assign-portal`

Install the required dependencies:

`py -m pip install -r requirements.txt`

## Run the Application

`py app.py`

Open http://localhost:5000 in the browser.

## Run Automated Tests

`py -m pytest -v`

## Run the Report Receiver

`py receiver/report_receiver.py`

The Flask report receiver runs on host 0.0.0.0 and port 5001. Received reports are saved in `receiver/test-report.json`.

## Jenkins CI Pipeline

The Jenkins pipeline will use a Controller-Agent architecture to automate dependency installation, testing, report generation, artifact archiving and report delivery.

Report receiver endpoint:

`http://host.docker.internal:5001/report`

## Developed By

Name: Mahreen Malik

Registration Number: FA23-BSE-006

Course: CSC418 – DevOps for Cloud Computing

Assignment: 03
Jenkins SCM polling verification.
