# docker build -t python-flow .
# docker run --env-file .env python-flow

FROM python:3.9-slim-buster
ARG APP_NAME=python-flow

# user
ARG USER_ID=1001
ARG GROUP_ID=1001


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

# RUN addgroup --gid $GROUP_ID user &&\
#     adduser --disabled-password --gecos '' --uid $USER_ID --gid $GROUP_ID user
# USER user

ENTRYPOINT [ "python", "./src/example_for_docker.py" ]
