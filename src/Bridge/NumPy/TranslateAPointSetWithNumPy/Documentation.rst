:name: TranslateAPointSetWithNumPy

Translate a PointSet with NumPy
===============================

.. index::
   single: PointSet
   pair: PointSet; NumPy

Synopsis
--------

Shift the coordinates of 3D landmarks with NumPy, and rebuild an ITK PointSet
that keeps the value attached to each landmark.

``itk.array_from_vector_container`` copies the coordinates to a NumPy array with
one row per landmark. ``SetPoint`` copies each shifted row to a new PointSet.
The original PointSet does not change.

Results
-------

Output::

  Original coordinates:
  [[1. 2. 3.]
   [4. 5. 6.]]
  Translated coordinates:
  [[11.  2.  3.]
   [14.  5.  6.]]
  Translated values: [0.8 0.9]

Code
----

Python
......

.. literalinclude:: Code.py
   :language: python
   :lines: 1, 16-

Classes demonstrated
--------------------

.. breathelink:: itk::PointSet
