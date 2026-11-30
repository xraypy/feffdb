import pathlib
from feffdb import FeffDatabase
from larch.xafs import feff8l

fdb = FeffDatabase()

feffpath_info = fdb.get_feffdat_full('VO206')

feffdir = pathlib.Path('Feff_VO206')
feffdir.mkdir(exist_ok=True)

with open(feffdir/'feff.inp', 'w') as fh:
    fh.write(feffpath_info['feffinp'])

feff8l(folder=feffdir)
