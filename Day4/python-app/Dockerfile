FROM registry.access.redhat.com/ubi8/python-312:1796245363 

WORKDIR /deployments
COPY requirements.txt .
COPY app.py .

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8090

ENTRYPOINT ["python", "app.py"]
