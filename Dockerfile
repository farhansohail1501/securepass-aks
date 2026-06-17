#Start from a small Python base image
FROM python:3.11-slim

#Set the working folder inside the box
WORKDIR /app

#Copy the shopping list first
COPY requirements.txt .

#Install the packages from the list
RUN pip install --no-cache-dir -r requirements.txt

#Copy the rest of the app (app.py + templates)
COPY . .

#Tell Docker the app uses port 5000
EXPOSE 5000

#The command that starts the app
CMD ["python", "app.py"]