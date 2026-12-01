FROM alpine:3.20

# Ставим Python и Flask через apk (так правильно в Alpine)
RUN apk add --no-cache python3 py3-flask

COPY app.py /app/app.py

CMD ["python3", "/app/app.py"]
