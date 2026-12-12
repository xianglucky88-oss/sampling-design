ARG PYTHON_IMAGE=python:3.11.2-slim-bullseye
FROM ${PYTHON_IMAGE}
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
COPY . .
RUN python -c "import sys; assert sys.version_info[:3] == (3, 11, 2), sys.version"
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
