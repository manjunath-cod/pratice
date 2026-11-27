FROM python:3.14

WORKDIR /bank-app

COPY bank.py .

CMD ["python", "bank.py"]