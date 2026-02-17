# Test configuration
# Uncomment and configure based on your test framework

# Example with Unity:
# add_executable(test_project test_project.c ../src/project.c)
# target_include_directories(test_project PRIVATE ../include)
# target_link_libraries(test_project PRIVATE unity)
# add_test(NAME test_project COMMAND test_project)

# Example with simple test:
add_executable(test_example test_example.c ../src/project.c)
target_include_directories(test_example PRIVATE ../include)
add_test(NAME test_example COMMAND test_example)
