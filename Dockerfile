# Build from Python 3.8 slim
FROM python:3.9-slim

# Import all scripts
COPY . ./

# Read version from build argument
ARG VERSION
ENV APP_VERSION=${VERSION}

RUN echo "Building version ${APP_VERSION}"

RUN pip install -r requirements.txt

# Add entry point to run the script
CMD [ "bash" ]
