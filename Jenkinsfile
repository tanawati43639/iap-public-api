pipeline {
  agent any

  environment {
    GHCR_REPO = 'ghcr.io/tanawati43639/iap-public-api'
    TAG       = "${env.BUILD_NUMBER}-${env.GIT_COMMIT.take(7)}"
  }

  stages {

    stage('Build image') {
      steps {
        sh "docker build -t ${GHCR_REPO}:${TAG} ."
      }
    }

    stage('Push to GHCR') {
      steps {
        withCredentials([string(credentialsId: 'ghcr-token', variable: 'GH_TOKEN')]) {
          sh "echo \$GH_TOKEN | docker login ghcr.io -u tanawati43639 --password-stdin"
        }
        sh "docker push ${GHCR_REPO}:${TAG}"
      }
    }

  }
}
