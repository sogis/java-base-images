FROM ghcr.io/graalvm/native-image-community:25i6-25.0.5.1-ol9-20261124@sha256:7d303a2e4e267a65d26bb1f5df5ea647ce24f158b4ec2f908a661928b6764e3a
USER 0
ENTRYPOINT []
ENV JAVA_HOME=/usr/lib64/graalvm/graalvm-community-java25i6
ENV PATH="$JAVA_HOME/bin:$PATH"
RUN echo "$JAVA_HOME" > /etc/sogis-jdk && test -x "$JAVA_HOME/bin/java"
ENV HOME=/builder GRADLE_USER_HOME=/builder/.gradle
RUN mkdir -p /builder/.gradle /workspace && chgrp -R 0 /builder /workspace && chmod -R g=u /builder /workspace
WORKDIR /workspace
USER 1001:0
