#!/usr/bin/env python

# Copyright NumFOCUS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#        https://www.apache.org/licenses/LICENSE-2.0.txt
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import itk
import numpy as np

PointSetType = itk.PointSet[itk.F, 3]

# Two 3D landmarks, each with a value
landmarks = PointSetType.New()
landmarks.SetPoint(0, (1.0, 2.0, 3.0))
landmarks.SetPoint(1, (4.0, 5.0, 6.0))
landmarks.SetPointData(0, 0.8)
landmarks.SetPointData(1, 0.9)

# Copy to NumPy: one (x, y, z) row, and one value, per landmark
original_coordinates = itk.array_from_vector_container(landmarks.GetPoints())
values = itk.array_from_vector_container(landmarks.GetPointData())

# Shift every landmark along the x-axis
offset = np.array([10.0, 0.0, 0.0], dtype=np.float32)
coordinates = original_coordinates + offset

# Copy back to a new PointSet
translated = PointSetType.New()
for i, point in enumerate(coordinates.tolist()):
    translated.SetPoint(i, point)
translated.SetPointData(itk.vector_container_from_array(values))

translated_coordinates = itk.array_from_vector_container(translated.GetPoints())
translated_values = itk.array_from_vector_container(translated.GetPointData())
print(f"Original coordinates:\n{original_coordinates}")
print(f"Translated coordinates:\n{translated_coordinates}")
print(f"Translated values: {translated_values}")

np.testing.assert_array_equal(translated_coordinates, [[11, 2, 3], [14, 5, 6]])
np.testing.assert_array_equal(translated_values, values)
