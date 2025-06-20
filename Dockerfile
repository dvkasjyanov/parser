# docker build -t python-flow .
# docker run python-flow

FROM python:3.9-slim-buster
ARG APP_NAME=python-flow

WORKDIR /$APP_NAME
RUN set -eux && \
    apt-get update && \
    python -m pip install --no-cache-dir --upgrade --force --ignore-installed pip &&\
    python -m pip install --no-cache-dir --upgrade wheel &&\
    python -m venv .venv

ENV PATH="/$APP_NAME/.venv/bin:$PATH"


COPY requirements.txt requirements.txt
COPY ./src /$APP_NAME/src

RUN set -eux &&\
    pip install --no-cache-dir --requirement requirements.txt

ENTRYPOINT [ "python", "./src/example_for_docker.py" ]
