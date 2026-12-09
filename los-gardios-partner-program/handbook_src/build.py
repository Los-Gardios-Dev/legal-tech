"""Build the Hebrew Partner Handbook PDF from handbook.html + handbook.css.

Usage:  python build.py [output.pdf]
Requires WeasyPrint 70 (the version the original PDF was produced with; later
versions shift line breaks slightly).
"""
import os
import sys

import weasyprint

HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out', 'Los_Gardios_Partner_Handbook_HE.pdf')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
weasyprint.HTML(os.path.join(HERE, 'handbook.html')).write_pdf(out)
print('wrote', out)
