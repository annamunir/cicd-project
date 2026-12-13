pipeline {
    agent any

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t cicd-predictor:latest .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                                  usernameVariable: 'DH_USER',
                                                  passwordVariable: 'DH_PASS')]) {
                    sh '''
                        echo "$DH_PASS" | docker login -u "$DH_USER" --password-stdin
                        docker tag cicd-predictor:latest "$DH_USER/cicd-predictor:$BUILD_NUMBER"
                        docker tag cicd-predictor:latest "$DH_USER/cicd-predictor:latest"
                        docker push "$DH_USER/cicd-predictor:$BUILD_NUMBER"
                        docker push "$DH_USER/cicd-predictor:latest"
                        docker logout
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker compose up --build'
                sh 'ls -l test/output && head -5 test/output/predictions.csv'
            }
        }
    }
}
