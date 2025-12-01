#!/bin/bash

# initiate dial generation cron
cron -f &

# initiate gunicorn
# echo Starting gunicorn
gunicorn --workers=5 --threads=1 -b 0.0.0.0:8080 app:server

# initiate dial generation cron
# cron && tail -f /var/log/cron.log
