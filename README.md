# Campus Assignment Portal

## Student Information

- Name: Mahreen Malik
- Registration Number: FA23-BSE-006
- Course: CSC418 - DevOps
- Project: Final Lab

## Project Overview

The Campus Assignment Portal is a Flask-based web application that allows students to submit assignments. The project implements an automated CI/CD pipeline using Jenkins, Docker, Docker Compose and GitHub webhooks.

## Technologies Used

- Python and Flask
- Docker
- Docker Compose
- Jenkins
- GitHub
- ngrok
- Pytest
- JUnit
- Docker Hub

## Clone the Repository

```bash
git clone https://github.com/MahreenMalik05/campus-assign-portal.git
cd campus-assign-portal
```

## Run Using Docker

```bash
docker build -t campus-assign-portal:v1 .
docker volume create campus-portal-data
docker run -d --name campus-portal -p 5000:5000 -v campus-portal-data:/app/data campus-assign-portal:v1
```

Open http://localhost:5000 in your browser.

## Run Tests Using Docker

```bash
docker run --rm campus-assign-portal:v1 python -m pytest -v
```

## Run Using Docker Compose

Remove the standalone container first if it exists.

```bash
docker rm -f campus-portal
docker volume create campus-portal-data
docker compose up -d --build
```

## Run Tests Using Docker Compose

```bash
docker compose run --rm tests
```

## Stop and Restart the Application

```bash
docker compose down
docker compose up -d
```

The application uses an external named volume called
campus-portal-data to preserve submission records.

The docker compose down -v command removes Compose-managed
volumes, but it does not remove this external volume.

## Jenkins CI/CD Pipeline

The pipeline contains the following stages:

1. Checkout
2. Environment Check
3. Build
4. Test with Docker
5. Test with Compose
6. Deploy
7. Health Check
8. Publish to Docker Hub

GitHub webhooks automatically trigger the pipeline after a
repository push.

Deployment occurs only when both testing stages pass.
If a test fails, deployment is skipped and the existing
application and submission data remain unchanged.

JUnit reports are published in Jenkins, and temporary test
containers are removed after execution.

## Persistent Data Verification

```bash
docker volume ls
docker volume inspect campus-portal-data
docker exec campus-portal cat /app/data/submissions.json
```

## Application Health Verification

```bash
docker ps
docker inspect --format '{{.State.Health.Status}}' campus-portal
```

## Docker Hub Integration

Successfully tested and healthy application images are
published to Docker Hub using Git commit SHA tags.

Docker Hub Repository:
https://hub.docker.com/r/mahreen006/campus-assign-portal

Docker Hub credentials are securely stored in Jenkins
Credentials Manager.

## Conclusion

This project demonstrates automated building, testing,
conditional deployment, persistent storage, container
health monitoring and automated Docker image publishing.
