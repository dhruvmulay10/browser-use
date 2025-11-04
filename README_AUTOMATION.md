# UrbanPiper Report Automation

This project automates the download of reports from UrbanPiper using a Python script, Docker, and Kubernetes.

## Local Setup

1.  **Prerequisites**:
    *   Python 3.8+
    *   pip

2.  **Installation**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Environment Variables**:
    Create a `.env` file in the project root with the following content:
    ```
    URBANPIPER_EMAIL="your_email@example.com"
    URBANPIPER_PASSWORD="your_password"
    ```

4.  **Running the script**:
    ```bash
    python urban_piper_download.py
    ```
    To run in headless mode:
    ```bash
    python urban_piper_download.py --headless
    ```

## Docker Build/Run

1.  **Build the Docker image**:
    ```bash
    docker build -t browseros:latest .
    ```

2.  **Run the Docker container**:
    ```bash
    docker run -it --rm --shm-size=2g \
      -e URBANPIPER_EMAIL="your_email@example.com" \
      -e URBANPIPER_PASSWORD="your_password" \
      -v $(pwd)/downloads:/app/downloads \
      -v $(pwd)/logs:/app/logs \
      -v $(pwd)/screenshots:/app/screenshots \
      browseros:latest
    ```

## Kubernetes Deployment

1.  **Create the Secret**:
    First, create a Kubernetes secret to hold your UrbanPiper credentials. Make sure to replace the email and password with your actual credentials, base64 encoded.

    You can create the secret with the following command, replacing the placeholder values:
    ```bash
    kubectl create secret generic urbanpiper-secrets \
      --from-literal=email='your_email@example.com' \
      --from-literal=password='your_password'
    ```

2.  **Apply the Deployment**:
    ```bash
    kubectl apply -f deployment.yaml
    ```
    This will create a CronJob that runs the report download script every 6 hours.

## Environment Variables

*   `URBANPIPER_EMAIL`: Your UrbanPiper login email.
*   `URBANPIPER_PASSWORD`: Your UrbanPiper login password.

## Error Handling and Recovery

*   The script is designed to be resilient to UI changes by using robust selectors and waits.
*   If an error occurs, the script will:
    *   Take a screenshot of the page and save it to the `screenshots` directory.
    *   Log the error to `logs/urbanpiper.log` and the console.
*   The Kubernetes CronJob is configured to `restartPolicy: OnFailure`, so it will attempt to rerun a failed job.
