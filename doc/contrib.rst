.. include:: _config.rst

.. _contributing:

Contributing
=====================================

At this writing, `FeffDB` contains several hundred EXAFS Paths for
dozens of absorbing atoms. This is already useful, but it is far from
complete.  We intend to continue adding EXAFS Paths, and welcome
contributions either in the form of complete calculations to add or
suggested structures to include.  If you would like contribute
calculations to `FeffDB`, there are three ways to contribute discussed
below.

In general, we prefer that calculations use FEFF8.5L, but if you have
a specific reason for using a different version, please let us know.
In all cases, submissions will be reviewed, and some or all the
proposed Feff Paths may be added to the distributed database.  We will
maintain a history of versions in the `FeffDB` database itself.  We
expect to publish updates periodically, but not more than a few times
per year.



`Larix` users: GitHub Pull Request
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you are using `Larix` for EXAFS analysis, you can already use
acalculations from `FeffDB` for modeling EXAFS data, and also to refine
EXAFS background subtraction.

If you use `Larix` to do EXAFS calculations, you will have a folder in
your home folder called `.larch` (perhaps `C:\Users\<Username>\.larch`
on Windows).  This will have a `feff` subfolder with each caclulation.


Several of the calculations used to make the current `FeffDB` database
are copies of such folders, located at
https://github.com/xraypy/feffdb/tree/main/source_data/Larix. You will
notice that these folders include the following files:

  1. the starting CIF file
  2. `Feff.inp` -- the Feff input file
  3. `files.dat` -- a listing of Feff path files
  4. `feff0001.dat`, and perhaps up to `feff0010.dat` - the Feff Data files.

If you are familiar with using git and GitHub, you could add folders
to the `source_data/Larix` folder (maybe trimming any of the larger
intermediate ".bin" and ".log" files) and make a Pull Request.



Create GitHub Issue with CIF and/or Feff.inp file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can also create a GitHub Issue with the CIF file and Feff.inp
file, or simply requesting a ligand or structure to add.

Send your local `feffdat.db`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Finally, if you add Paths to your local `feffdat.db`, you can send
that to the authors either by email or shared folder.  If needed, we
will consider adding an upload page for these.
