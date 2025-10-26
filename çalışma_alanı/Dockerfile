FROM python:3.12-slim

WORKDIR /1234/

COPY ./code/ .


RUN pip install bandit

CMD bandit -r .