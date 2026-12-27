pipeline {
    agent {
        label 'fa23-bse-006-linux'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
        timestamps()
    }

    triggers {
        githubPush()
    }

    environment {
        PORTAL_IMAGE = "campus-assign-portal:${BUILD_NUMBER}"
        DOCKER_TEST = "campus-docker-test-${BUILD_NUMBER}"
        COMPOSE_TEST = "campus-compose-test-${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Check') {
            steps {
                sh '''
                    echo "Build Number: $BUILD_NUMBER"
                    echo "Agent: $NODE_NAME"
                    docker version
                    docker compose version
                    docker volume inspect campus-portal-data
                    rm -rf reports
                    mkdir -p reports
                '''
            }
        }

        stage('Build') {
            steps {
                sh '''
                    docker build -t "$PORTAL_IMAGE" .
                    docker image inspect "$PORTAL_IMAGE"
                '''
            }
        }

        stage('Test with Docker') {
            steps {
                script {
                    int status = sh(
                        script: '''
                            docker run --name "$DOCKER_TEST" \
                                -e DATA_DIR=/tmp/test-data \
                                "$PORTAL_IMAGE" \
                                python -m pytest -v \
                                --junitxml=/tmp/docker-results.xml
                        ''',
                        returnStatus: true
                    )

                    sh '''
                        docker cp "$DOCKER_TEST":/tmp/docker-results.xml \
                            reports/docker-results.xml
                    '''

                    if (status != 0) {
                        error('Docker tests failed. Deployment blocked.')
                    }
                }
            }
            post {
                always {
                    sh 'docker rm -f "$DOCKER_TEST" || true'
                }
            }
        }

        stage('Test with Compose') {
            steps {
                script {
                    int status = sh(
                        script: '''
                            docker compose run \
                                --no-deps \
                                --name "$COMPOSE_TEST" \
                                tests python -m pytest -v \
                                --junitxml=/tmp/compose-results.xml
                        ''',
                        returnStatus: true
                    )

                    sh '''
                        docker cp "$COMPOSE_TEST":/tmp/compose-results.xml \
                            reports/compose-results.xml
                    '''

                    if (status != 0) {
                        error('Compose tests failed. Deployment blocked.')
                    }
                }
            }
            post {
                always {
                    sh 'docker rm -f "$COMPOSE_TEST" || true'
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    echo "Both test stages passed."
                    docker rm -f campus-portal || true
                    docker compose up -d --no-build portal
                    docker compose ps
                    docker volume inspect campus-portal-data
                '''
            }
        }

        stage('Health Check') {
            steps {
                timeout(time: 2, unit: 'MINUTES') {
                    sh '''
                        for i in $(seq 1 20); do
                            STATUS=$(docker inspect \
                                --format="{{.State.Health.Status}}" \
                                campus-portal)

                            echo "Health status: $STATUS"

                            if [ "$STATUS" = "healthy" ]; then
                                docker exec campus-portal python -c \
                                "import urllib.request; r=urllib.request.urlopen('http://localhost:5000/', timeout=5); print('HTTP Status:', r.status); assert r.status == 200"
                                exit 0
                            fi

                            sleep 5
                        done

                        echo "Health check failed."
                        exit 1
                    '''
                }
            }
        }
        stage('Publish to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USER',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        COMMIT_SHA=$(git rev-parse HEAD)
                        HUB_IMAGE="mahreen006/campus-assign-portal:$COMMIT_SHA"

                        echo "$DOCKERHUB_TOKEN" | docker login \
                            --username "$DOCKERHUB_USER" \
                            --password-stdin

                        docker tag "$PORTAL_IMAGE" "$HUB_IMAGE"
                        docker push "$HUB_IMAGE"

                        echo "Published image: $HUB_IMAGE"

                        docker logout
                    '''
                }
            }
        }

    }

    post {
        always {
            junit testResults: 'reports/*.xml',
                  allowEmptyResults: true

            archiveArtifacts artifacts: 'reports/*.xml',
                             allowEmptyArchive: true

            sh '''
                docker rm -f "$DOCKER_TEST" || true
                docker rm -f "$COMPOSE_TEST" || true
            '''

            echo 'Pipeline execution completed.'
        }

        success {
            echo 'Build, tests, deployment and health check successful.'
        }

        failure {
            echo 'Pipeline failed. Check the failed stage and test reports.'
        }
    }
}

