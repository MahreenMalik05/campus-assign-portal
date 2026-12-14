pipeline {
    agent {
        label 'fa23-bse-006-linux'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('* * * * *')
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
                    echo "Job Name: $JOB_NAME"
                    echo "Build Number: $BUILD_NUMBER"
                    echo "Agent Name: $NODE_NAME"
                    python3 --version
                    git --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .jenkins-venv
                    .jenkins-venv/bin/python -m pip install -r requirements.txt
                    .jenkins-venv/bin/python -m pip install pytest-json-report
                '''
            }
        }

        stage('Test') {
            steps {
                script {
                    int testStatus = sh(
                        script: '''
                            rm -f test-report.json pytest-report.json
                            .jenkins-venv/bin/python -m pytest -v \
                            --json-report \
                            --json-report-file=pytest-report.json
                        ''',
                        returnStatus: true
                    )

                    env.TEST_EXIT_CODE = testStatus.toString()

                    if (testStatus != 0) {
                        currentBuild.result = 'FAILURE'
                    }
                }
            }
        }

        stage('Generate Report') {
            steps {
                sh '''
                    .jenkins-venv/bin/python - <<'PY'
import json
import os
from pathlib import Path

data = json.loads(Path("pytest-report.json").read_text())
summary = data.get("summary", {})

report = {
    "student": "Mahreen Malik",
    "registration_number": "FA23-BSE-006",
    "job_name": os.environ.get("JOB_NAME"),
    "build_number": os.environ.get("BUILD_NUMBER"),
    "agent_name": os.environ.get("NODE_NAME"),
    "commit": os.environ.get("GIT_COMMIT"),
    "status": "PASSED" if os.environ.get("TEST_EXIT_CODE") == "0" else "FAILED",
    "total": summary.get("total", 0),
    "passed": summary.get("passed", 0),
    "failed": summary.get("failed", 0),
    "errors": summary.get("error", 0),
    "skipped": summary.get("skipped", 0),
    "tests": data.get("tests", [])
}

Path("test-report.json").write_text(
    json.dumps(report, indent=4)
)

print(json.dumps(report, indent=4))
PY
                '''
            }
        }

        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'test-report.json,pytest-report.json',
                                 fingerprint: true
            }
        }

        stage('Send Report') {
            steps {
                sh '''
                    curl --fail --show-error \
                    -X POST \
                    -H "Content-Type: application/json" \
                    --data-binary @test-report.json \
                    http://host.docker.internal:5001/report
                '''
            }
        }
    }

    post {
        always {
            echo 'Pipeline execution completed.'
        }
        success {
            echo 'All tests passed successfully.'
        }
        failure {
            echo 'Pipeline failed. Check test reports and console output.'
        }
    }
}
