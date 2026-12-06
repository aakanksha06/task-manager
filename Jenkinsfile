
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'task-manager'
        CONTAINER_NAME = 'task-manager-app'
    }

    stages {

        stage('Source Code Checkout') {
            steps {
                echo 'Fetching source code from GitHub'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated application tests'
                sh 'docker run --rm ${IMAGE_NAME}:${BUILD_NUMBER} python -m unittest discover -s tests -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying Task Manager application'

                sh '''
                    docker rm -f ${CONTAINER_NAME} || true

                    docker run -d \
                    --name ${CONTAINER_NAME} \
                    -p 5000:5000 \
                    ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check the console output.'
        }
    }
}
