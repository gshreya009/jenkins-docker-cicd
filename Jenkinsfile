
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install pytest
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    echo "Checking Jenkins workspace"
                    pwd
                    ls -la

                    echo "Checking Dockerfile"
                    if [ -f Dockerfile ]; then
                        echo "Dockerfile FOUND"
                        cat Dockerfile
                    else
                        echo "Dockerfile NOT FOUND"
                    fi

                    echo "Checking Git tracking"
                    git ls-files -s Dockerfile
                '''

                sh 'docker build -t shreya-python-app:latest .'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline Completed Successfully!'
        }

        failure {
            echo 'CI/CD Pipeline Failed!'
        }
    }
}

