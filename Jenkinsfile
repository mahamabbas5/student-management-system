
pipeline {
    agent any

    stages {
        stage('Checkout Application') {
            steps {
                checkout scm
            }
        }

        stage('Build Application Docker Image') {
            steps {
                sh 'docker build -t student-management-app .'
            }
        }

        stage('Start Application') {
            steps {
                sh '''
                    docker rm -f student-app || true
                    docker run -d \
                        --name student-app \
                        -p 5000:5000 \
                        student-management-app
                '''
            }
        }

        stage('Check Application Health') {
            steps {
                sh '''
                    for i in $(seq 1 20); do
                        if curl -fsS http://localhost:5000/health; then
                            exit 0
                        fi
                        sleep 3
                    done
                    exit 1
                '''
            }
        }
    }
}
