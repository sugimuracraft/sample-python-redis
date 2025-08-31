FROM python:3.12-slim
ENV PYTHONUNBUFFERED 1

RUN mkdir /opt/app
WORKDIR /opt/app
# ADD requirements.lock /opt/app/
ADD requirements.txt /opt/app/
RUN pip install --upgrade pip
# RUN pip install -r requirements.lock
RUN pip install -r requirements.txt
