FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . /app/

RUN python manage.py migrate

CMD ["gunicorn", "catspy.wsgi:application", "--bind", "0.0.0.0:8000"]