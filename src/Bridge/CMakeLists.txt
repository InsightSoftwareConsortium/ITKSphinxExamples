set(
  Bridge_MODULES
  VtkGlue
  NumPy
)

if(ENABLE_QUICKVIEW)
  add_subdirectory_if_module_enabled(VtkGlue)
endif()

# A pip-installed itk also enables these examples, without the ITKBridgeNumPy module.
if(ITK_WRAP_PYTHON)
  add_subdirectory(NumPy)
endif()

foreach(_module ${Bridge_MODULES})
  add_module_archives(${_module})
endforeach()
