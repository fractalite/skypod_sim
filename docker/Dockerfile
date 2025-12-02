FROM osrf/ros:noetic-desktop-full

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=noetic
ENV CATKIN_WS=/root/catkin_ws

# Install dependencies
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-catkin-tools \
    python3-rosdep \
    git \
    vim \
    wget \
    curl \
    build-essential \
    cmake \
    ros-${ROS_DISTRO}-gazebo-ros-pkgs \
    ros-${ROS_DISTRO}-gazebo-ros-control \
    ros-${ROS_DISTRO}-effort-controllers \
    ros-${ROS_DISTRO}-joint-state-controller \
    ros-${ROS_DISTRO}-robot-state-publisher \
    ros-${ROS_DISTRO}-xacro \
    ros-${ROS_DISTRO}-tf \
    ros-${ROS_DISTRO}-tf2-ros \
    ros-${ROS_DISTRO}-geometry-msgs \
    ros-${ROS_DISTRO}-sensor-msgs \
    ros-${ROS_DISTRO}-std-msgs \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip3 install \
    numpy \
    scipy \
    matplotlib \
    pandas \
    pyyaml

# Create catkin workspace
RUN mkdir -p ${CATKIN_WS}/src
WORKDIR ${CATKIN_WS}

# Initialize rosdep
RUN rosdep update

# Copy source code
COPY . ${CATKIN_WS}/src/skypod_sim/

# Build workspace
RUN /bin/bash -c "source /opt/ros/${ROS_DISTRO}/setup.bash && \
    cd ${CATKIN_WS} && \
    catkin_make"

# Source workspace in bashrc
RUN echo "source /opt/ros/${ROS_DISTRO}/setup.bash" >> /root/.bashrc
RUN echo "source ${CATKIN_WS}/devel/setup.bash" >> /root/.bashrc

# Set working directory
WORKDIR ${CATKIN_WS}

# Default command
CMD ["/bin/bash"]
