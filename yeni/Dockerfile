FROM ros:humble-ros-base

WORKDIR /ws

# Kopyala kaynak kodları
COPY src /ws/src

# Sistem bağımlılıkları
RUN apt-get update && apt-get install -y python3-colcon-common-extensions python3-pip && rm -rf /var/lib/apt/lists/*

# Kullanılan shell'i bash yap
SHELL ["/bin/bash", "-lc"]

# Setup ve build
RUN source /opt/ros/humble/setup.bash && \
    pip3 install -U setuptools
RUN . /opt/ros/humble/setup.bash && colcon build --symlink-install

# Entrypoint
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]

