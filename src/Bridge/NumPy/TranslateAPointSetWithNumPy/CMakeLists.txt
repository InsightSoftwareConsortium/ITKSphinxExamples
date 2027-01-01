cmake_minimum_required(VERSION 3.22.1)

project(TranslateAPointSetWithNumPy)

find_package(ITK REQUIRED)

install(
  FILES
    Code.py
    CMakeLists.txt
  DESTINATION
    share/ITKSphinxExamples/Code/Bridge/NumPy/TranslateAPointSetWithNumPy
  COMPONENT Code
)

enable_testing()

if(ITK_WRAP_PYTHON)
  add_test(
    NAME TranslateAPointSetWithNumPyTestPython
    COMMAND
      ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/Code.py
  )
endif()
