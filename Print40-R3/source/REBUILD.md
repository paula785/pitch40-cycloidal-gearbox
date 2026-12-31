# Reproduce the models

Use an isolated Python 3.10 environment. Install the packages in requirements.txt. From the extracted R3 directory run the following commands, replacing MODEL each time with Core40, Unit5, Unit8 or Duo40. Complete the standalone builds before running Duo40 loads.py because it compares their production meshes. Generated files overwrite their counterparts. Use a working copy.

    python source/build.py MODEL --mesh
    python source/build.py MODEL --step
    python source/fit.py MODEL
    python source/check.py MODEL
    python source/loads.py MODEL
    python source/viewer.py MODEL
    python source/alternate.py MODEL --mesh
    python source/alternate.py MODEL --step

The mesh builder creates MODEL/_mesh for the viewer and alternate input checks. It includes simplified purchased parts. Only MODEL/print contains production STLs. The STEP builder checks the solids and exports nominal assemblies in millimetres. Gear profiles are sampled involutes with rounded tips and roots, encoded as degree-one splines through the sample points. They are editable solids without a CAD feature history. Re-import tests may take several minutes.

The geometry, lists, checks and HTML mechanism viewers are generated. The written guides, landing page, checksums and preview images are release material. Update them separately after edits. Geometric and fastener parameters are interdependent. Any change to axial stack, ring orientation, ratio, tooth count, material or bolt lengths requires renewed fit and strength review. The force model is illustrative.
