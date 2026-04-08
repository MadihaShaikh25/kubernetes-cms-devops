@echo off

echo Setting Minikube Docker Environment...
@FOR /f "tokens=*" %%i IN ('minikube -p minikube docker-env --shell cmd') DO @%%i

echo Building Docker Image...
docker build -t flask-k8s-app .

echo Deploying to Kubernetes...
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml

echo Opening Service...
minikube service flask-service