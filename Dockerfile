FROM python:3.12.12-alpine

COPY tic-tac-toe.py /app/

WORKDIR /app

CMD ["python", "tic-tac-toe.py"]
