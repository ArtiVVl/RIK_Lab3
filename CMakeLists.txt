cmake_minimum_required(VERSION 3.16)

project(SurveyFormApp VERSION 1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Qt6 REQUIRED COMPONENTS Widgets)

qt_standard_project_setup()

qt_add_executable(SurveyFormApp
    src/main.cpp
    src/mainwindow.cpp
    src/mainwindow.h
)

target_link_libraries(SurveyFormApp PRIVATE Qt6::Widgets)

set_target_properties(SurveyFormApp PROPERTIES
    WIN32_EXECUTABLE TRUE
)
