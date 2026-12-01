.. include:: _config.rst

.. _motivation:

Motivation
===============================

`Feff`_ is a collection of programs for calculating X-ray absorption
and related spectroscopies.  The code and research that went into the
physical insight for these calculations originated with the work of
`John Rehr`_ and his research group.  The work here focuses on some of
the earliest work from Rehr's group to calculate EXAFS contrubutions
for selected photoelectron scattering paths for an absorber and
scatterer pair.  The emphasis here is on fist-shell scattering, or
near-neighbor paths which usually dominate the EXAFS scattering and
can be used in a semi-automated way.

When calculating EXAFS, Feff considers the contribuion for each
*scattering path* taken by the photo-electron, and calculates each of
these contributions separately.  This allows users to investigate the
individual contributions and treat EXAFS data as a *Sum of Paths*.

While setting and running a Feff calculation is not too difficult or
slow, it is still some work, and it is possible to make some bad (or
even "wrong") choices and end up with a problematic result.  The Feff
EXAFS caclulation needs to start with a a cluster of atoms
representing a candidate structure with one atom identifies as the
"absorber" - the atom absorbing the X-ray, and the X-ray edge or
core-level electron to be removed.  The atomic cluster does not need
to be too big (5 to 10 Angstroms is almost always sufficient).  There
is not any requirement on crystallinity, and simulated structures can
be used.  But in practice, starting with a crystal structure is an
easy way to generate an atomic cluster for Feff, and programs and
libraries such as `larixite`_ and tools in `pymatgen`_ that can help
generate a Feff input file starting with a crystal structure stored in
a CIF file.

FeffDB is a collection of such Feff EXAFS calculations, including the
resulting Feff Data file (say, `feff0001.dat`), the Feff input file
('Feff.inp'), and the structure CIF file used to generate that Feff
input file.  Some CIF files may generate multiple unique Feff input
files.  For some Feff calculations, more than one Path may be stored.
The current emphasis is on first-shell EXAFS calculations, and the
expectation is that EXAFS calculations for an absorber-scatterer pair
(and edge) may not need to be stored if another path as a distance
within 0.03 Angtroms of existing Path.


The data (Feff Data file, Feff input file, and CIF Structure File) are
all stored in a single SQLite database file, typically called
`feffdat.db`.  The structure of the database is described in
:ref:`database`, and the Python library that can be used
to extract and add data to this database is discussed in
:ref:`usage`.
