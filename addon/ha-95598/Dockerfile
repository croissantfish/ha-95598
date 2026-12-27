# syntax=docker/dockerfile:1
FROM python:3.15-slim-trixie

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV SET_CONTAINER_TIMEZONE=true
ENV CONTAINER_TIMEZONE=Asia/Shanghai
ENV TZ=Asia/Shanghai
ENV PYTHON_IN_DOCKER=PYTHON_IN_DOCKER
ENV BROWSER_HEADLESS=true
ENV BROWSER_DISABLE_SANDBOX=false

ARG BUILD_VERSION=dev
ARG PIP_INDEX_URL=https://mirrors.cernet.edu.cn/pypi/web/simple
ENV VERSION=${BUILD_VERSION}

WORKDIR /app

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    set -eux; \
    rm -f /etc/apt/apt.conf.d/docker-clean; \
    if [ -f /etc/apt/sources.list.d/debian.sources ]; then \
        printf '%s\n' \
            'Types: deb' \
            'URIs: mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian' \
            'Suites: trixie trixie-updates trixie-backports' \
            'Components: main contrib non-free non-free-firmware' \
            'Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg' \
            '' \
            'Types: deb-src' \
            'URIs: mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian' \
            'Suites: trixie trixie-updates trixie-backports' \
            'Components: main contrib non-free non-free-firmware' \
            'Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg' \
            '' \
            'Types: deb' \
            'URIs: mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian-security' \
            'Suites: trixie-security' \
            'Components: main contrib non-free non-free-firmware' \
            'Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg' \
            '' \
            'Types: deb-src' \
            'URIs: mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian-security' \
            'Suites: trixie-security' \
            'Components: main contrib non-free non-free-firmware' \
            'Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg' \
            > /etc/apt/sources.list.d/debian.sources; \
        : > /etc/apt/sources.list; \
    else \
        printf '%s\n' \
            'deb mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie main contrib non-free non-free-firmware' \
            'deb-src mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie main contrib non-free non-free-firmware' \
            'deb mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie-updates main contrib non-free non-free-firmware' \
            'deb-src mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie-updates main contrib non-free non-free-firmware' \
            'deb mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie-backports main contrib non-free non-free-firmware' \
            'deb-src mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian trixie-backports main contrib non-free non-free-firmware' \
            'deb mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian-security trixie-security main contrib non-free non-free-firmware' \
            'deb-src mirror+https://mirrors.cernet.edu.cn/api/apt/mirrorlist/debian-security trixie-security main contrib non-free non-free-firmware' \
            > /etc/apt/sources.list; \
    fi; \
    apt-get --allow-releaseinfo-change update; \
    apt-get install -y --no-install-recommends chromium chromium-driver fonts-noto-cjk gosu tzdata; \
    ln -snf /usr/share/zoneinfo/$TZ /etc/localtime; \
    echo $TZ > /etc/timezone; \
    dpkg-reconfigure --frontend noninteractive tzdata

COPY rootfs/app/requirements.txt /tmp/requirements.txt

RUN --mount=type=cache,target=/root/.cache/pip \
    cd /tmp \
    && set -eu \
    && pip config set global.index-url "${PIP_INDEX_URL}" \
    && PIP_ROOT_USER_ACTION=ignore pip install \
        --disable-pip-version-check \
        --retries 10 \
        --timeout 120 \
        -r requirements.txt \
    && rm -f requirements.txt \
    && find /usr/local/lib/python3.15/site-packages -type d \( -name __pycache__ -o -name test -o -name tests \) -prune -exec rm -rf '{}' + \
    && find /usr/local/lib/python3.15/site-packages -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete

ENV LANG=C.UTF-8

RUN groupadd --gid 1000 app \
    && useradd --uid 1000 --gid app --create-home app \
    && mkdir -p /app/data \
    && chown -R app:app /app

COPY --chown=app:app rootfs/app/scripts /app/scripts
COPY --chown=app:app rootfs/app/captcha_solver /app/captcha_solver
COPY --chown=app:app rootfs/app/config /app/config
COPY run.sh /run.sh
RUN chmod a+x /run.sh

HEALTHCHECK --interval=60s --timeout=5s --start-period=120s --retries=2 \
    CMD python3 -m scripts.tools.healthcheck

CMD ["/run.sh"]
