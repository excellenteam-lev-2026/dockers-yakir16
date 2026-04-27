FROM alpine:3.19

RUN apk add --no-cache openjdk17 python3 py3-pip

WORKDIR /app

RUN pip install flask --break-system-packages

COPY . .

EXPOSE 5000

CMD ["python3", "java-executor.py"]