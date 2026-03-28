FROM python:3.10-slim
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /srv/backend
COPY requirements.txt /srv/backend/requirements.txt
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r /srv/backend/requirements.txt
COPY src /srv/backend/src
COPY migrations /srv/backend/migrations
COPY entrypoint.sh /srv/backend/entrypoint.sh
RUN chmod +x /srv/backend/entrypoint.sh
EXPOSE 8000
CMD ["/srv/backend/entrypoint.sh"]
