FROM python:3.12

ENV PYTHONUNBUFFERD=1

WORKDIR /app

COPY reg.txt /mysite/

RUN pip install --upgrabe pip && \
    pip install -r reg.txt


COPY nginx/nginx.conf /etc/nginx/conf.d/

COPY . /mysite/

