
#!/bin/bash
# Start X virtual framebuffer
Xvfb :1 -screen 0 1280x800x24 &
# Start window manager
export DISPLAY=:1
xfce4-session &
# Start noVNC
websockify -D --web=/usr/share/novnc/ 6080 localhost:5900
