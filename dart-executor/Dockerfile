FROM python:3.11-slim


RUN apt-get update && apt-get install -y curl unzip \
    && curl -O https://storage.googleapis.com/dart-archive/channels/stable/release/latest/sdk/dartsdk-linux-x64-release.zip \
    && unzip dartsdk-linux-x64-release.zip -d /usr/lib/ \
    && ln -s /usr/lib/dart-sdk/bin/dart /usr/bin/dart

WORKDIR /app

RUN pip install flask

COPY . .

EXPOSE 5000

CMD ["python", "dart-executor.py"]