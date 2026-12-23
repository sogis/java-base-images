FROM registry.access.redhat.com/ubi9/openjdk-25-runtime:1.24@sha256:c6e944af232e8e82208477035da00d5a887138a02cb5d407fa66bea9ba4be5b7
USER 0
ENTRYPOINT []
ENV JAVA_HOME=/usr/lib/jvm/java-25-openjdk
ENV PATH="$JAVA_HOME/bin:$PATH"
RUN echo "$JAVA_HOME" > /etc/sogis-jdk && test -x "$JAVA_HOME/bin/java"
ENV HOME=/tmp
WORKDIR /app
USER 1001:0
