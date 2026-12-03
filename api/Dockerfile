FROM python:3.11-slim

WORKDIR /app

#install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -requirements.txt

#COPY Application code from local file create file in container vm with same name
COPY main.py . 

#Make default directory for files storage
RUN mkdir -p /home/processedfiles

#Expose port for the vm hosting the
EXPOSE 80

#Execute the gunicorn server process
CMD [ "gunicorn","--bind","0.0.0.0:80","--workers","2","--access-logfile","-","main:app" ]