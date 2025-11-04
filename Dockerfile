FROM mcr.microsoft.com/playwright/python:v1.48.0-jammy

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN playwright install --with-deps chromium

ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright
ENV PYTHONUNBUFFERED=1

VOLUME ["/app/downloads"]

CMD ["python", "urban_piper_download.py", "--headless"]
