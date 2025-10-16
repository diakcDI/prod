FROM python:3.11

# что бы логи в консоль вышет пробрасывались
ENV PYTHONUNBUFFERED=0

WORKDIR /app

COPY poetry.lock pyproject.toml ./

RUN pip install --upgrade pip && \
    pip install poetry
RUN poetry config virtualenvs.create false --local
RUN poetry install --no-root

COPY mysite .