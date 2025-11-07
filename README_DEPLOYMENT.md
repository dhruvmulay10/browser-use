
# Browser-Use Automation Deployment Guide

This guide provides all the steps needed to build, deploy, and debug the Browser-Use automation service in a Kubernetes cluster.

## 1. Prerequisites

- `docker` CLI installed and configured.
- `kubectl` CLI installed and configured to point to your Kubernetes cluster.
- A Docker registry (like GCR, Docker Hub, etc.) to push your image to.

## 2. Build and Push the Docker Image

First, you need to build the Docker image and push it to your container registry.

1.  **Build the image:**
    ```bash
    docker build -t us-central1-docker.pkg.dev/PROJECT_ID/browseros-repo/browseruse:latest .
    ```
    *(Replace `us-central1-docker.pkg.dev/PROJECT_ID/browseros-repo` with your actual registry path)*

2.  **Push the image:**
    ```bash
    docker push us-central1-docker.pkg.dev/PROJECT_ID/browseros-repo/browseruse:latest
    ```

## 3. Create Kubernetes Secrets

The application expects login credentials to be supplied via a Kubernetes Secret named `site-credentials`.

Create a file named `secret.yaml`:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: site-credentials
type: Opaque
stringData:
  email: "your-email@example.com"
  password: "your-super-secret-password"
```

Apply it to your cluster:
```bash
kubectl apply -f secret.yaml
```

## 4. Deploy the Application

With the image pushed and secrets created, you can now deploy the application.

1.  **Apply the PersistentVolumeClaims (PVCs):**
    These will store your downloaded files and logs.
    ```bash
    kubectl apply -f pvc.yaml
    ```

2.  **Deploy the Pod:**
    This will create the `browseruse-test` pod.
    ```bash
    kubectl apply -f deployment.yaml
    ```

## 5. Debugging and Verification

### View Logs

To see the live output from the automation script and supervisor, run:
```bash
kubectl logs -f pod/browseruse-test
```

### Access the Live Browser View (noVNC)

You can watch the browser in real-time, which is extremely useful for debugging.

1.  **Port-forward from the pod to your local machine:**
    ```bash
    kubectl port-forward pod/browseruse-test 6080:6080
    ```

2.  **Open your web browser** and navigate to:
    [http://localhost:6080/vnc.html](http://localhost:6080/vnc.html)

You should see the XFCE desktop environment where the Chromium browser will run.

### Check Downloaded Files

To verify that files were downloaded, you can `exec` into the pod and list the contents of the downloads directory.

```bash
kubectl exec -it pod/browseruse-test -- /bin/bash
```

Once inside the pod, check the directory:
```bash
ls -l /app/downloads
```

## 6. Next Steps: Convert to a CronJob

Once you have verified that the automation runs correctly, you can convert the `Pod` definition into a `CronJob` for scheduled execution.

Here is an example `cronjob.yaml`:

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: browseruse-nightly-run
spec:
  schedule: "0 2 * * *" # Runs every day at 2 AM
  jobTemplate:
    spec:
      template:
        spec:
          # --- Copy the entire 'spec' section from your deployment.yaml here ---
          # --- (containers, volumes, etc.) ---
          containers:
            - name: browseruse
              image: us-central1-docker.pkg.dev/PROJECT_ID/browseros-repo/browseruse:latest
              # ... rest of the container spec
          volumes:
            # ... rest of the volumes spec
          restartPolicy: OnFailure
```
