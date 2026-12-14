from __future__ import print_function

import os
import py_compile
import sys
import zipfile

ROOT = os.path.dirname(__file__)
SCRIPTS = (
    ('automatic_university_enrollment.py', 'AutomaticUniversityEnrollment.ts4script'),
    ('automatic_university_take_notes.py', 'AutomaticUniversityTakeNotes.ts4script'),
)

if sys.version_info[:2] != (3, 7):
    raise SystemExit('Build requires Python 3.7.x. Detected: {}.{}.{}'.format(*sys.version_info[:3]))

for source_name, output_name in SCRIPTS:
    source = os.path.join(ROOT, source_name)
    output = os.path.join(ROOT, output_name)
    temp_pyc = os.path.join(ROOT, source_name[:-3] + '.pyc')
    py_compile.compile(source, cfile=temp_pyc, doraise=True)
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as archive:
        archive.write(temp_pyc, source_name[:-3] + '.pyc')
    os.remove(temp_pyc)
    print('Created: {}'.format(output_name))

bundle = os.path.join(ROOT, 'UniversityMods-Split.zip')
with zipfile.ZipFile(bundle, 'w', zipfile.ZIP_DEFLATED) as archive:
    for _, output_name in SCRIPTS:
        archive.write(os.path.join(ROOT, output_name), output_name)
print('Created: UniversityMods-Split.zip')
