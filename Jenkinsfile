// =============================================================
// Jenkinsfile
// Declarative Jenkins Pipeline for "Automated Website Deployment
// using CI/CD".
//
// This pipeline runs automatically whenever Jenkins detects a new
// commit (via a webhook or polling) on the connected GitHub repo.
//
// Beginner note: a Jenkins "Pipeline" is just a script written in
// Groovy syntax that describes stages (Clone -> Install -> Test ->
// Build -> Deploy). Jenkins runs each stage in order and stops
// immediately if one fails, so broken code never reaches
// deployment.
// =============================================================

pipeline {

    // Run on any available Jenkins agent (a machine with Docker + Python installed).
    agent any

    environment {
        // Name/tag for the Docker image we build in this pipeline.
        IMAGE_NAME = "cicd-demo-website"
        IMAGE_TAG  = "build-${BUILD_NUMBER}"
        CONTAINER_NAME = "cicd-demo-website"
        APP_PORT = "5000"
    }

    stages {

        // -----------------------------------------------------
        // STAGE 1: Clone the GitHub repository
        // -----------------------------------------------------
        stage('Clone Repository') {
            steps {
                echo 'Cloning source code from GitHub...'
                // If this Jenkinsfile is used inside a "Pipeline script from SCM"
                // job, Jenkins already checks out the repo automatically.
                // The explicit checkout below makes the step visible/explicit
                // for learning purposes, and works for "Multibranch Pipeline" too.
                checkout scm
            }
        }

        // -----------------------------------------------------
        // STAGE 2: Install Python dependencies
        // -----------------------------------------------------
        stage('Install Dependencies') {
            steps {
                echo 'Setting up a virtual environment and installing dependencies...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r app/requirements.txt
                '''
            }
        }

        // -----------------------------------------------------
        // STAGE 3: Run basic automated tests
        // -----------------------------------------------------
        stage('Run Tests') {
            steps {
                echo 'Running pytest test suite...'
                sh '''
                    . venv/bin/activate
                    pytest app/tests/test_app.py -v
                '''
            }
        }

        // -----------------------------------------------------
        // STAGE 4: Build the Docker image
        // -----------------------------------------------------
        stage('Build Docker Image') {
            steps {
                echo "Building Docker image: ${IMAGE_NAME}:${IMAGE_TAG}"
                sh '''
                    docker build -t $IMAGE_NAME:$IMAGE_TAG -t $IMAGE_NAME:latest .
                '''
            }
        }

        // -----------------------------------------------------
        // STAGE 5: Deploy and run the container
        // -----------------------------------------------------
        stage('Deploy Container') {
            steps {
                echo 'Stopping any previous container and deploying the new one...'
                sh '''
                    # Remove old container if it exists (ignore errors if it doesn't)
                    docker rm -f $CONTAINER_NAME || true

                    # Run the new container in detached mode
                    docker run -d \
                        --name $CONTAINER_NAME \
                        -p $APP_PORT:5000 \
                        $IMAGE_NAME:latest
                '''
            }
        }
    }

    // -----------------------------------------------------------
    // POST ACTIONS: run regardless of / depending on pipeline result
    // -----------------------------------------------------------
    post {
        success {
            echo '✅ Pipeline completed successfully! App is deployed at http://localhost:5000'
        }
        failure {
            echo '❌ Pipeline failed. Check the stage logs above for details.'
        }
        always {
            echo 'Cleaning up workspace...'
            sh 'rm -rf venv'
        }
    }
}
