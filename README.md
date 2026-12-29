# Python Application CI/CD Pipeline Using Jenkins and Docker

## Project Overview

This project demonstrates a basic CI/CD pipeline using Jenkins, GitHub, Python, Pytest, and Docker.

The main objective is to automate the process of checking out source code, installing dependencies, running automated tests, and building a Docker image.

I developed this project to gain practical knowledge of DevOps tools and understand how application testing and packaging can be automated.

## Technologies Used

- **Linux (Ubuntu):** Development environment
- **Git:** Version control
- **GitHub:** Source code repository
- **Python:** Application development
- **Pytest:** Automated testing
- **Jenkins:** CI/CD pipeline automation
- **Docker:** Application containerization

## Project Structure

```text
jenkins-docker-cicd/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── Dockerfile
├── Jenkinsfile
├── .gitignore
└── README.md
```

## Project Implementation

### 1. Python Application
- Created a simple Python application.
- Implemented a greeting function.
- Implemented an addition function.

### 2. Automated Testing
- Created test cases using Pytest.
- Tested the greeting function and addition functionality.
- Successfully executed all three test cases.

### 3. Docker Configuration
- Created a Dockerfile using the Python 3.12 slim base image.
- Configured the application working directory.
- Copied application files into the Docker image.
- Configured the command to execute the Python application.

### 4. Jenkins CI/CD Pipeline

Created a Jenkinsfile with the following stages:

| Stage | Description |
|---|---|
| Checkout | Retrieves source code from GitHub |
| Install Dependencies | Creates a Python virtual environment and installs Pytest |
| Run Tests | Executes automated Python tests |
| Build Docker Image | Builds the Docker image |

## Pipeline Workflow

```text
GitHub Repository
       |
       v
Jenkins Checkout
       |
       v
Install Dependencies
       |
       v
Run Pytest
       |
       v
Build Docker Image
       |
       v
Docker Image Created
       |
       v
Run Docker Container
```

Note: Docker container execution was verified manually after the Jenkins image build.

## Execution and Results

### Run Docker Image

```bash
docker run shreya-python-app:latest
```

### Application Output

```text
Hello, Developer! Welcome to Jenkins CI/CD.
Addition: 30
```

### Docker Image Verification

```bash
docker images
```

Successfully created the Docker image:

`shreya-python-app:latest`

## Final Outcome

- Successfully configured a Jenkins CI/CD pipeline.
- Successfully connected Jenkins with GitHub.
- Executed three Python test cases successfully.
- Built a Docker image through Jenkins.
- Successfully ran the Python application inside a Docker container.

## Key Learnings

- Linux and Ubuntu basics
- Git and GitHub operations
- Jenkins pipeline configuration
- CI/CD fundamentals
- Python automated testing using Pytest
- Docker images and containers
- Basic troubleshooting and debugging

## Author

**Shreya Goudar**



