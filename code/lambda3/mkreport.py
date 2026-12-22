"""Fills the generated tables into REPORT.md (tokens @@NAME@@).  usage: python mkreport.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def rd(name):
    return open(os.path.join(HERE, 'logs', name), encoding='utf-8', errors='replace').read()
def between(txt, a, b=None):
    i = txt.index(a)
    j = txt.index(b, i + len(a)) if b else len(txt)
    return txt[i:j].rstrip() + '\n'
fits = rd('fits.txt'); tabs = rd('tables.txt'); st = rd('structure3.txt')
rep = {
    'TABLE_MAIN': between(tabs, '| K |', '\ndata.json'),
    'FITS_2B': between(fits, '(2b)', '\n(3)'),
    'FITS_3': between(fits, '(3)', '\n(4)'),
    'FITS_4': between(fits, '(4)', '\n(5)'),
    'FITS_5': between(fits, '(5)', '\n(6)'),
    'FITS_6': between(fits, '(6)'),
    'STRUCT': st,
}
fn = os.path.join(HERE, 'REPORT.md')
s = open(fn, encoding='utf-8').read()
for k, v in rep.items():
    s = s.replace('@@' + k + '@@', v.rstrip())
left = re.findall(r'@@[A-Z0-9_]+@@', s)
open(fn, 'w', encoding='utf-8').write(s)
print('tokens left:', left)
