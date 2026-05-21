# spargere_rar

Scop: test de spargere parola pentru o arhiva RAR folosind un wordlist.

## Cerinte
- Python 3
- pachetul `rarfile`
- un backend RAR in PATH (WinRAR/UnRAR/7-Zip)

## Fisiere necesare (in acelasi folder)
- `arhiva.rar`
- `parole.txt`

## Rulare
Din folderul `spargere_rar`:

```powershell
c:/Users/danny/PycharmProjects/.venv/Scripts/python.exe .venv/spargere.py
```

## Note
- Daca vezi eroarea "Cannot find working tool", inseamna ca `rarfile` nu gaseste WinRAR/UnRAR/7-Zip in PATH.
- Scriptul cauta `arhiva.rar` si `parole.txt` in path-urile setate in cod.
