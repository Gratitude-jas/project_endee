FROM ubuntu:22.04

WORKDIR /app
COPY . /app

# Install build tools + wget + sudo + lsb-release
RUN apt-get update && apt-get install -y \
    build-essential cmake git wget sudo gnupg lsb-release software-properties-common

# Make scripts executable
RUN chmod +x install.sh run.sh

# Build Endee
RUN ./install.sh --release --avx2

EXPOSE 8080

# Start Endee server
CMD ["./run.sh"]