# Agri Bekker Winkel

- Toonbank (tablet in die winkel): https://agribekker-ops.github.io/winkel/toonbank/
- Back office (Jaco, Lizelle, Kate): https://agribekker-ops.github.io/winkel/backoffice/

Die Apps Script-kode, die toetse en die volledige uitleg van hoe die winkel en die taakbord saamwerk, is in die taakbord-repo: **Agribekker-ops/taakbord → apps-script/README.md**. Lees dit eerste.

Hier:
- `toonbank/` is die app self. Wysig net `toonbank/index.html`.
- `backoffice/index.html` word gemaak met `python3 tools/maak-backoffice.py`. Draai dit na elke verandering aan die toonbank.
- Verander jy `sw.js`, verhoog die cache-nommer (`winkel-toonbank-vN` / `winkel-backoffice-vN`).
- Die toonbank en back office lê langs mekaar (nie binne mekaar nie) sodat elkeen as 'n eie app met 'n eie ikoon geïnstalleer kan word.
