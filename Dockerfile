# Base image with Playwright and Python
FROM mcr.microsoft.com/playwright/python:v1.48.0-jammy

# 1. Install dependencies for VNC, window manager, and supervisor
RUN apt-get update && apt-get install -y \
    supervisor \
    xvfb \
    xfce4 \
    novnc \
    websockify \
    && rm -rf /var/lib/apt/lists/*

# 2. Set up working directory and copy project files
WORKDIR /app
COPY . .

# 3. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 4. Create directories for logs and downloads
RUN mkdir -p /app/logs /app/downloads

# 5. Copy supervisor configuration and VNC launch script
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY launch.sh /usr/local/bin/launch.sh
RUN chmod +x /usr/local/bin/launch.sh

# 6. Expose noVNC port
EXPOSE 6080

# 7. Start supervisor
CMD ["/usr/bin/supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]