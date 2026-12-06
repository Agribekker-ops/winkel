# Maak backoffice/index.html uit toonbank/index.html. Draai dit elke keer nadat toonbank/index.html verander het:
#   python3 tools/maak-backoffice.py
import pathlib
r = pathlib.Path(__file__).resolve().parent.parent
h = (r / 'toonbank' / 'index.html').read_text(encoding='utf-8')
bo = h.replace('<head>', '<head>\n<!-- OUTOMATIES GEMAAK uit ../toonbank/index.html (tools/maak-backoffice.py). Moenie hier wysig nie. -->', 1)
bo = bo.replace('<script src="config.js"></script>', '<script>window.BO_MODE=true</script>\n<script src="config.js"></script>', 1)
bo = bo.replace('<title>Agri Bekker Winkel</title>', '<title>Winkel Back office</title>').replace('<meta name="theme-color" content="#2f6b3a">', '<meta name="theme-color" content="#5d6656">')
(r / 'backoffice' / 'index.html').write_text(bo, encoding='utf-8')
print('backoffice/index.html bygewerk')
