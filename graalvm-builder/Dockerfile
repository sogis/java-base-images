FROM ghcr.io/graalvm/native-image-community:25i6-25.0.5.1-ol9-20261124@sha256:7d303a2e4e267a65d26bb1f5df5ea647ce24f158b4ec2f908a661928b6764e3a
USER 0
# Oracle Linux 9 AppStream, security errata for kernel-headers
RUN set -eu; arch=$(rpm --eval '%{_arch}'); \
    case "$arch" in \
      aarch64) sum=46a05df159653826f49e42c7e280f879f6bb079b08b8ac39f84ad74654ae2716 ;; \
      x86_64) sum=816c51913e636e8e25064d287c7e811eac1d6442db62d2ced46634e5ee8b76f3 ;; \
      *) exit 1 ;; esac; \
    curl -fsSL "https://yum.oracle.com/repo/OracleLinux/OL9/appstream/$arch/getPackage/kernel-headers-5.14.0-741.31.1.el9_9.$arch.rpm" -o /tmp/headers.rpm; \
    echo "$sum  /tmp/headers.rpm" | sha256sum -c -; \
    rpm --import /etc/pki/rpm-gpg/RPM-GPG-KEY-oracle; \
    rpm -K /tmp/headers.rpm; rpm -U /tmp/headers.rpm; rm /tmp/headers.rpm
ENTRYPOINT []
ENV JAVA_HOME=/usr/lib64/graalvm/graalvm-community-java25i6
ENV PATH="$JAVA_HOME/bin:$PATH"
RUN echo "$JAVA_HOME" > /etc/sogis-jdk && test -x "$JAVA_HOME/bin/java"
ENV HOME=/builder GRADLE_USER_HOME=/builder/.gradle
RUN mkdir -p /builder/.gradle /workspace && chgrp -R 0 /builder /workspace && chmod -R g=u /builder /workspace
WORKDIR /workspace
USER 1001:0
