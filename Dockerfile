FROM python:3.12

# Create a working directory.
RUN mkdir wd
WORKDIR wd

RUN apt-get update

RUN apt-get install -y cron

# Install Python dependencies.
COPY requirements.txt .
RUN pip3 install -r requirements.txt

# Copy the rest of the codebase into the image
COPY . ./
COPY dash_cmd.sh .

RUN chmod +x dash_cmd.sh

ADD crontab /etc/cronjob

RUN crontab /etc/cronjob

# Create the log file to be able to run tail
RUN touch /var/log/cron.log

# Run the command on container startup
CMD ["./dash_cmd.sh"]
