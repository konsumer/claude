cmake_minimum_required(VERSION 3.14)
project(project-name VERSION 1.0.0 LANGUAGES C)

# Set C standard
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

# Export compile commands for IDE support
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Build type
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

# Compiler flags
set(CMAKE_C_FLAGS_DEBUG "-g -O0 -Wall -Wextra -pedantic")
set(CMAKE_C_FLAGS_RELEASE "-O3 -DNDEBUG")

# Include FetchContent for dependency management
include(FetchContent)

# Example: Fetch a dependency (Unity test framework)
# Uncomment to use:
# FetchContent_Declare(
#   unity
#   GIT_REPOSITORY https://github.com/ThrowTheSwitch/Unity.git
#   GIT_TAG v2.5.2
# )
# FetchContent_MakeAvailable(unity)

# Include directories
include_directories(${PROJECT_SOURCE_DIR}/include)

# Source files
file(GLOB_RECURSE SOURCES "src/*.c")

# Main executable
add_executable(${PROJECT_NAME} ${SOURCES})

# Example: Link against fetched dependency
# target_link_libraries(${PROJECT_NAME} PRIVATE unity)

# Tests (optional)
option(BUILD_TESTS "Build tests" OFF)
if(BUILD_TESTS)
  enable_testing()
  add_subdirectory(tests)
endif()

# Install target
install(TARGETS ${PROJECT_NAME} DESTINATION bin)
