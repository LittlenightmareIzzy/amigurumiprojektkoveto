import tkinter as tk
from tkinter import messagebox
from fonalkezelovhi import FonalTervezoVHI


class AmigurumiAlkalmazasVHI:
    def __init__(self, abl):
        self.abl = abl
        self.abl.title("Amigurumi fonal- és sortervező")
        self.abl.geometry("640x500")
        self.kezelo = FonalTervezoVHI()
        self.felulet_epitese()
        self.lista_frissitese()

    def felulet_epitese(self):
        urlap_keret = tk.Frame(self.abl)
        urlap_keret.pack(fill="x", padx=10, pady=8)

        tk.Label(urlap_keret, text="Minta / figura neve:").grid(row=0, column=0, padx=6, pady=4, sticky="w")
        self.nev_mezo = tk.Entry(urlap_keret, width=30)
        self.nev_mezo.grid(row=0, column=1, padx=6, pady=4, sticky="w")

        tk.Label(urlap_keret, text="Fonal megnevezése:").grid(row=1, column=0, padx=6, pady=4, sticky="w")
        self.fonal_mezo = tk.Entry(urlap_keret, width=30)
        self.fonal_mezo.grid(row=1, column=1, padx=6, pady=4, sticky="w")

        tk.Label(urlap_keret, text="Összes sor száma:").grid(row=2, column=0, padx=6, pady=4, sticky="w")
        self.sor_mezo = tk.Entry(urlap_keret, width=12)
        self.sor_mezo.grid(row=2, column=1, padx=6, pady=4, sticky="w")

        tk.Label(urlap_keret, text="Sor / gramm arány:").grid(row=3, column=0, padx=6, pady=4, sticky="w")
        self.arany_mezo = tk.Entry(urlap_keret, width=12)
        self.arany_mezo.insert(0, "1.5")
        self.arany_mezo.grid(row=3, column=1, padx=6, pady=4, sticky="w")

        tk.Label(urlap_keret, text="Gombolyag súlya (g):").grid(row=4, column=0, padx=6, pady=4, sticky="w")
        self.gombolyag_mezo = tk.Entry(urlap_keret, width=12)
        self.gombolyag_mezo.insert(0, "50")
        self.gombolyag_mezo.grid(row=4, column=1, padx=6, pady=4, sticky="w")

        hozzaad_gomb = tk.Button(urlap_keret, text="Minta hozzáadása", command=self.minta_hozzaadasa)
        hozzaad_gomb.grid(row=5, column=0, columnspan=2, padx=6, pady=6, sticky="w")

        self.lista = tk.Listbox(self.abl, width=76, height=9, exportselection=False)
        self.lista.pack(padx=10, pady=4)
        self.lista.bind("<<ListboxSelect>>", self.kivalasztas_esemeny)

        gomb_keret = tk.Frame(self.abl)
        gomb_keret.pack(fill="x", padx=10, pady=6)

        plusz_gomb = tk.Button(gomb_keret, text="+1 sor kész", command=self.sor_noveles)
        plusz_gomb.pack(side="left", padx=4)

        plusz10_gomb = tk.Button(gomb_keret, text="+10 sor kész", command=self.sor_noveles_10)
        plusz10_gomb.bind("<Button-3>", self.gyors_visszalepes)
        plusz10_gomb.pack(side="left", padx=4)

        torles_gomb = tk.Button(gomb_keret, text="Kijelölt törlése", command=self.minta_torlese)
        torles_gomb.pack(side="left", padx=12)

        keszek_gomb = tk.Button(gomb_keret, text="Készek törlése", command=self.keszek_torlese)
        keszek_gomb.pack(side="left", padx=4)

        self.allapot_cimke = tk.Label(self.abl, text="Válassz ki egy mintát a listából.")
        self.allapot_cimke.pack(anchor="w", padx=10, pady=6)

    def minta_hozzaadasa(self):
        nev = self.nev_mezo.get().strip()
        fonal = self.fonal_mezo.get().strip()
        if not nev or not fonal:
            messagebox.showwarning("Hiányzó adat", "Add meg a minta nevét és a fonalat.")
            return
        try:
            ossz_sor = int(self.sor_mezo.get())
            sor_per_gramm = float(self.arany_mezo.get())
            gombolyag_gramm = float(self.gombolyag_mezo.get())
        except ValueError:
            messagebox.showerror("Hibás szám", "A sorok és grammok mezőkbe érvényes számot írj.")
            return

        self.kezelo.projekt_hozzaadasa(nev, fonal, ossz_sor, sor_per_gramm, gombolyag_gramm)
        self.nev_mezo.delete(0, tk.END)
        self.fonal_mezo.delete(0, tk.END)
        self.sor_mezo.delete(0, tk.END)
        uj_index = len(self.kezelo.projektek) - 1
        self.lista_frissitese()
        if uj_index >= 0:
            self.lista.selection_clear(0, tk.END)
            self.lista.selection_set(uj_index)
            self.lista.activate(uj_index)
            self.allapot_frissitese(uj_index)

    def allapot_frissitese(self, idx):
        if 0 <= idx < len(self.kezelo.projektek):
            proj = self.kezelo.projektek[idx]
            self.allapot_cimke.config(
                text=f"{proj['nev']} | {proj['fonal']} | {proj['kesz_sor']}/{proj['ossz_sor']} sor | ~{proj['szukseges_gramm']} g ({proj['gombolyag_db']} gombolyag)"
            )

    def kivalasztas_esemeny(self, event):
        kivalasztott = self.lista.curselection()
        if kivalasztott:
            self.allapot_frissitese(kivalasztott[0])

    def sor_leptet_esemeny(self, lepes):
        kivalasztott = self.lista.curselection()
        if not kivalasztott:
            messagebox.showinfo("Nincs kijelölés", "Előbb kattints egy mintára a listában.")
            return
        idx = kivalasztott[0]
        self.kezelo.sor_leptetese(idx, lepes)
        self.lista_frissitese()
        self.lista.selection_clear(0, tk.END)
        self.lista.selection_set(idx)
        self.lista.activate(idx)
        self.allapot_frissitese(idx)

    def sor_noveles(self):
        self.sor_leptet_esemeny(1)

    def sor_noveles_10(self):
        self.sor_leptet_esemeny(10)

    def gyors_visszalepes(self, event):
        self.sor_leptet_esemeny(-1)

    def minta_torlese(self):
        kivalasztott = self.lista.curselection()
        if not kivalasztott:
            messagebox.showinfo("Nincs kijelölés", "Előbb válaszd ki a törlendő mintát a listából.")
            return
        idx = kivalasztott[0]
        proj = self.kezelo.projektek[idx]
        valasz = messagebox.askyesno(
            "Minta törlése",
            f"Biztosan törlöd ezt a mintát?\n{proj['nev']} ({proj['kesz_sor']}/{proj['ossz_sor']} sor)"
        )
        if valasz:
            self.kezelo.projekt_torlese(idx)
            self.lista_frissitese()
            if self.kezelo.projektek:
                uj_idx = min(idx, len(self.kezelo.projektek) - 1)
                self.lista.selection_clear(0, tk.END)
                self.lista.selection_set(uj_idx)
                self.lista.activate(uj_idx)
                self.allapot_frissitese(uj_idx)
            else:
                self.allapot_cimke.config(text="Nincs minta a listában.")

    def keszek_torlese(self):
        torolt_db = self.kezelo.kesz_projektek_torlese()
        self.lista_frissitese()
        if torolt_db == 0:
            messagebox.showinfo("Nincs kész minta", "Nincs olyan minta, amely elérte volna a teljes sorszámot.")
        else:
            self.allapot_cimke.config(text=f"Törölve: {torolt_db} kész minta.")

    def lista_frissitese(self):
        self.lista.delete(0, tk.END)
        for proj in self.kezelo.projektek:
            szoveg = f"{proj['nev']} ({proj['fonal']}) - {proj['kesz_sor']}/{proj['ossz_sor']} sor - {proj['gombolyag_db']} gombolyag"
            self.lista.insert(tk.END, szoveg)


root = tk.Tk()
app = AmigurumiAlkalmazasVHI(root)
root.mainloop()