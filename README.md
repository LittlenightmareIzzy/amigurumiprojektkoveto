HALLGATÓ
Varga Henrietta Izabella (JBUXHO)

Feladat leírása
Az alkalmazás egy grafikus asztali segédprogram amigurumi minták és fonaligények nyilvántartására. A felhasználó felvehet új mintadarabokat, kiszámíthatja a várható fonalmennyiséget és a szükséges gombolyagok számát, valamint gomb- és listaeseményekkel követheti az elkészült sorokat. Az adatok mentése és betöltése JSON fájlban történik. A program indítása a python main.py paranccsal történik, a beépített tkinter és math, valamint a json és os modulok segítségével.

MODULOK ÉS A MODULOKBAN HASZNÁLT FÜGGVÉNYEK
- tkinter: Tk, Frame, Label, Entry, Button, Listbox, END
- tkinter.messagebox: showwarning, showerror, showinfo, askyesno
- math: ceil, floor, fabs
- json: load, dump
- os: path.abspath, path.dirname, path.join, path.exists
- fonalkezelovhi: szamol_gombolyag_vhi

OSZTÁLY(OK)
- FonalTervezoVHI: kezeli az amigurumi minták listáját, a sorok léptetését, a kész és kijelölt minták törlését, valamint a JSON fájlba mentést/betöltést.
- AmigurumiAlkalmazasVHI: felépíti a grafikus felületet és kezeli a felhasználói eseményeket.
