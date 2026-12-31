# Reproduce R5

In a fresh working directory with the source folder copied inside, run these commands in sequence. The build writes to the parent of source. Use a separate new directory to avoid mixing generated files with a previous run. Tested on Windows with Python 3.10 and the included pinned packages.

~~~text
python -m pip install -r source/requirements.txt
python source/build.py --mesh
python source/build.py --step
python source/fit.py
python source/selection.py
python source/selection.py --step
python source/input_m3.py
python source/input_m3.py --step
python source/loads.py
python source/stack.py
python source/support.py
python source/contact.py
python source/sweep.py
python source/check.py
python source/viewer.py
~~~

Optional slicer audit with the full path to the PrusaSlicer 2.9.8 console executable on Windows

~~~text
python source/slice_audit.py "path-to-console.exe"
python source/slice_audit.py "path-to-console.exe" --fine
~~~

The slicer audit creates temporary virtual toolpaths and keeps only summaries. Its geometry settings are incomplete for actual hardware. No print-ready machine instructions are supplied. Use a profile for the actual printer and filament.

All source dimensions use mm and radians. Reduction, pressure angle, indexing, tooth thickness, bearing shoulders, post lengths and hardware are interdependent. The STEP files use sampled profiles represented by linear splines. The assembly is a compound. See placement.csv for names and transforms. The two thin plates, key and flange STL files are already reoriented for printing. The internal _mesh cache uses assembly orientations and can be regenerated. The guide, screenshots, purchasing notes, test record and archive manifests are release materials outside the CAD generator.

The main checks cover the standard assembly. The selectable planets have separate profile checks. The M3 check substitutes the input at home. The viewer animates ideal motion and represents each bearing by its overall envelope. It omits all race motion, contact loading, motor, frame and arm. Rigid and radial sweeps ignore elastic motion, fit variation and screw threads. Carrier taper clearance is checked at the inter-slice section level. Never infer a safe working load from a valid solid.
