FROM python:3.13

RUN apt-get update && apt-get install -y

WORKDIR app/

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

