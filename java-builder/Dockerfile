FROM registry.access.redhat.com/ubi9/openjdk-25:1.24@sha256:9eb706927c66d17dd5b2b7dcaf1eda096f77ebaff6824393187324f6694ebdba
USER 0
ENTRYPOINT []
ENV JAVA_HOME=/usr/lib/jvm/java-25-openjdk
ENV PATH="$JAVA_HOME/bin:$PATH"
RUN echo "$JAVA_HOME" > /etc/sogis-jdk && test -x "$JAVA_HOME/bin/java"
ENV HOME=/builder GRADLE_USER_HOME=/builder/.gradle
RUN mkdir -p /builder/.gradle /workspace && chgrp -R 0 /builder /workspace && chmod -R g=u /builder /workspace
WORKDIR /workspace
USER 1001:0
