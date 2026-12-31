# Regenerate the print and CAD files

Use a clean directory with the source folder inside. Tested with Python 3.10, Windows, and the pinned dependencies. All generators resolve output paths from their own file locations. Back up any edits before regenerating. Geometry in mm. A normal build writes print files, then separate STEP exports. The assembly is a compound of solids with sampled involute profiles. Use placement.csv as the ID and transform map. The cutaway and stage PNGs are screenshots of the offline viewer and are optional.

~~~text
python -m pip install -r source/requirements.txt
python source/build.py --mesh
python source/build.py --step
python source/fit.py
python source/selection.py
python source/selection.py --step
python source/alternate.py
python source/alternate.py --step
python source/loads.py
python source/sweep.py
python source/check.py
python source/viewer.py
~~~

The intermediate _mesh directory contains unflipped solids for validation and display. Regenerate it with the first build command. The release omits that cache. The optional D input and selection parts have separate files. The STEP assembly, sweep and mass cover the standard assembly. The D-input script checks local nominal fit, and selection.py checks candidate profiles. Repeat all checks after edits. The source describes this layout specifically. Ratios, locations, hardware lengths and tolerances are linked and cannot be independently changed without redesign.
