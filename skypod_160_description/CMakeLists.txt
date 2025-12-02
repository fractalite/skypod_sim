cmake_minimum_required(VERSION 3.0.2)
project(skypod_160_description)

find_package(catkin REQUIRED)

catkin_package()

# Install URDF files
install(DIRECTORY urdf meshes config
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)
