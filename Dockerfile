FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends libtoxcore-dev ca-certificates && rm -rf /var/lib/apt/lists/*
RUN groupadd -g 10001 toxbot && useradd -u 10001 -g 10001 -m -s /usr/sbin/nologin toxbot
WORKDIR /app
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
USER toxbot
COPY --chown=10001:10001 src/ /app/
CMD ["python", "-c", "print('Experimental chatbot image; live networking disabled by default')"]
