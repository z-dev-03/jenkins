pipeline {
    agent any
    stages {
        stage('Install dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('Run ML script') {
            steps {
                sh 'python ml_pipeline.py'
            }
        }
    }
}
