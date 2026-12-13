
pipeline {
    agent any

    environment {
        COMMITTER_EMAIL = ''
    }

    stages {
        stage('Checkout Application') {
            steps {
                checkout scm

                script {
                    env.COMMITTER_EMAIL = sh(
                        script: 'git log -1 --format=%ae',
                        returnStdout: true
                    ).trim()

                    echo "Committer email: ${env.COMMITTER_EMAIL}"
                }
            }
        }

        stage('Checkout Selenium Tests') {
            steps {
                dir('selenium-tests') {
                    git branch: 'main',
                        url: 'https://github.com/mahamabbas5/student-management-selenium-tests.git'
                }
            }
        }

        stage('Build Docker Images') {
            steps {
                sh '''
                    docker build -t student-management-app .
                    docker build -t student-management-tests ./selenium-tests
                '''
            }
        }

        stage('Deploy Application') {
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
                    echo "Application health check failed"
                    exit 1
                '''
            }
        }

        stage('Run Selenium Tests') {
            steps {
                sh '''
                    docker run --rm \
                        -e BASE_URL=http://172.17.0.1:5000 \
                        student-management-tests
                '''
            }
        }
    }

    post {
        always {
            script {
                if (env.COMMITTER_EMAIL?.trim()) {
                    emailext(
                        to: env.COMMITTER_EMAIL,
                        subject: "Jenkins Build ${currentBuild.currentResult}: ${env.JOB_NAME}",
                        body: """
                        Hello,

                        Jenkins pipeline execution is complete.

                        Job: ${env.JOB_NAME}
                        Build: ${env.BUILD_NUMBER}
                        Result: ${currentBuild.currentResult}

                        Check the build details:
                        ${env.BUILD_URL}

                        Regards,
                        Jenkins
                        """
                    )
                } else {
                    echo 'Committer email not found. Email not sent.'
                }
            }
        }
    }
}
