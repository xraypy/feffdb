.. include:: _config.rst


.. _usage:

Python Usage
============================================

The `feffdb` Python module allows users to look up and extract Feff
paths, the associated Feff input files used to generate those paths,
and the CIF files (or possibly other structural files) that were used
to generate those Feff inputt files.  Basic EXAFS calculations of
:math:`\chi(k)` using the Feff Paths are also supported, though more
comprehensive tools for working with the Feff Paths are available in
`xraylarch`_.

Users can also add Feff Paths, along with the associated Feff input
file and CIF file, to their local copy of the database for later use.

Of course, CIF files can be found from a variety of sources.
Converting these to Feff input files is relatively easy with tools
such as `larixite`_.  And running Feff for EXAFS calculations is
relatively fast.  Still, having to find a suitable structure file and
run through this process is time-consuming and being able to access
calculations from a curated set of Paths has many benefits.


.. _dblocation:

Database location
~~~~~~~~~~~~~~~~~~~~~~~~

On installation, the version of the SQLite3 database distributed with
the Python package (`feffdat.db`_), is installed into the folder with
the Python code.  This folder may not be writeable by all users, for
example if it had been installed with elevated privileges or into a
system-with Python environment.  Users may want to add Feff Paths and
maintain a personal copy of FeffDB that survives reinstallation of the
Python package and can be used from multiple Python environments.


To accomodate having a user-specific FeffDB database, the Python
package will look in a user-specific folder for a valid FeffDB
database. This location depends on operation system, being

  +--------------------+-----------------------------------------------------------------+
  |  Operating System  |  default FeffDB location                                        |
  +====================+=================================================================+
  |  Windows           |  C:\Users\<UserName>\AppData\Local\feffdb\feffdb\feffdat.db     |
  +--------------------+-----------------------------------------------------------------+
  |  macOS             | /Users/<UserName>/Library/Application Support/feffdb/feffdat.db |
  +--------------------+-----------------------------------------------------------------+
  |  Linux             | /home/<UserName>/.local/feffdb/feffdat.db                       |
  +--------------------+-----------------------------------------------------------------+

By default, if this file is not found, the Python library will try to
copy it from the installed Python source directory.  If this cannot be
copied, the library will fall back to using the as-installed version.

You can specify using a different FeffDB database in two ways:

    1. setting the environmental variable FEFFDB_FILE
    2. explicitly setting the value of `dbname` to either the `feffdb`
       CLI or when creating the FeffDatabase object.

In both cases, the argument should be the full path to the FEFFDB
file.  To recap, the order for deciding which FEFFDB to use are:

    1. if explicity given, and that path exists, it is used.
    2. if FEFFDB_FILE environment variable is set, and that path exists, it is used.
    3. if the 'user-installed FEFFDB file` from the table above exists, it is used.
    4. if the 'user-installed FEFFDB file` does not exist, the
       installed FEFFDB is attempted to be copied to that location.
    5. finally, the installed FEFFDB is used.


.. module:: feffdb
.. currentmodule:: feffdb


:mod:`feffdb` functions
~~~~~~~~~~~~~~~~~~~~~~~~

These functions can be used from Python to look up the name of the
current FeffDB, or to create a new, empty version

.. autofunction:: get_feffdb

.. autofunction:: create_feffdb

As an example:

```
>>> from feffdb import get_feffdb
>>> get_feffdb()
PosixPath('/Users/Monk/Library/Application Support/feffdb/feffdat.db')
```


:class:`FefffDatabase`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: FeffDatabase


The main interface to `feffdb` is the :class:`FeffDatabase` class,
which can be used with:

    >>> from feffdb import FeffDatabase
    >>> fdb = FeffDatabase()
    >>> print(fdb)
    FeffDatabase('/Users/Monk/Library/Application Support/feffdb/feffdat.db') dbversion=0.9.0
    >>> for znpath in fdb.list_feffdat(absorber='Zn', scatterer='O'):
    ...     print(znpath['label'], znpath['reff'], znpath['edge'], znpath['formula')
    ZnO211 2.1105 K ZnCO3
    ZnO197 1.9738 K ZnO
    ZnO193 1.9335 K Zn3As2O6
    ...
    >>> feffdat_ZnO197 = fdb.get_feffdat('ZnO197')

Here, "feffdat_ZnO211" will be the text of the Feff Datafile for that path.


:class:`FefffDatabase` methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. automethod:: FeffDatabase.get_version


.. automethod:: FeffDatabase.get_feffdat


.. automethod:: FeffDatabase.get_feffdat_full

The `geometry` value will be a list (of length 'nleg') of atoms in the
scatterin path as taken from the Feff data file.  This will have the
absorber first, and then each atom in the path.  Each item in the list
will be a list of [AtomicSymbol, AtomicNumber, IPOT, AtomicMass, X, Y,
Z], where IPOT is the potential number in the Feff calculation (=0
always signifying the absorber) AtomicMass in AMU, and X, Y, Z in
Angstroms.

The values for the keywords ending with `_id` (so `feffdat_id`,
`feffinp_id`, `cif_id`, `cluster_id`, and `donator_id`) are the
integer row IDs for the corresponding tables.

If a structure has no CIF of Cluster (and only one of these makes
sense for any calculation) then those entries will be missing.

.. automethod:: FeffDatabase.list_feffdat

.. automethod:: FeffDatabase.get_feffinp

.. automethod:: FeffDatabase.get_feffinp_for_feffdat

.. automethod:: FeffDatabase.get_cifinp_for_feffinp

.. automethod:: FeffDatabase.add_feffdat

.. automethod:: FeffDatabase.add_feffinp

.. automethod:: FeffDatabase.add_cif_file

.. automethod:: FeffDatabase.add_cluster_file

.. automethod:: FeffDatabase.add_person

.. automethod:: FeffDatabase.get_person

.. automethod:: FeffDatabase.check_person_password

.. automethod:: FeffDatabase.get_feffdat_ratings


Example: Re-run Feff8
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As an example, we can extract a Feff input file, save it to disk and
use it to run Feff8L.  This uses the interface to run Feff8L from the
`xraylarch` project::


    import pathlib
    from feffdb import FeffDatabase
    from larch.xafs import feff8l

    # create a Feff Database
    fdb = FeffDatabase()

    feffpath_info = fdb.get_feffdat_full('VO206')

    feffdir = pathlib.Path('Feff_VO206')
    feffdir.mkdir(exist_ok=True)

    with open(feffdir/'feff.inp', 'w') as fh:
        fh.write(feffpath_info['feffinp'])

    # and now run Feff8
    feff8l(folder=feffdir)
