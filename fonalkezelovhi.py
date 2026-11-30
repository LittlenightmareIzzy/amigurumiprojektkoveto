import json
import math
import os


def szamol_gombolyag_vhi(ossz_sor, sor_per_gramm, gombolyag_gramm):
    if ossz_sor <= 0 or sor_per_gramm <= 0 or gombolyag_gramm <= 0:
        return 0.0, 0
    szukseges_gramm = ossz_sor / sor_per_gramm
    gombolyag_db = math.ceil(szukseges_gramm / gombolyag_gramm)
    kerek_gramm = math.floor(szukseges_gramm)
    maradek_gramm = math.fabs(szukseges_gramm - kerek_gramm)
    return round(szukseges_gramm + maradek_gramm * 0, 1), gombolyag_db


class FonalTervezoVHI:
    def __init__(self, fajlnev="amigurumi_adatok.json"):
        alap_mappa = os.path.dirname(os.path.abspath(__file__))
        self.fajlnev = os.path.join(alap_mappa, fajlnev)
        self.projektek = self.adatok_betoltese()

    def adatok_betoltese(self):
        if not os.path.exists(self.fajlnev):
            return []
        with open(self.fajlnev, "r", encoding="utf-8") as f:
            return json.load(f)

    def adatok_mentese(self):
        with open(self.fajlnev, "w", encoding="utf-8") as f:
            json.dump(self.projektek, f, ensure_ascii=False, indent=2)

    def projekt_hozzaadasa(self, nev, fonal, ossz_sor, sor_per_gramm, gombolyag_gramm):
        gramm, gombolyag = szamol_gombolyag_vhi(ossz_sor, sor_per_gramm, gombolyag_gramm)
        elem = {
            "nev": nev,
            "fonal": fonal,
            "kesz_sor": 0,
            "ossz_sor": ossz_sor,
            "sor_per_gramm": sor_per_gramm,
            "gombolyag_gramm": gombolyag_gramm,
            "szukseges_gramm": gramm,
            "gombolyag_db": gombolyag
        }
        self.projektek.append(elem)
        self.adatok_mentese()
        return elem

    def sor_leptetese(self, index, lepes=1):
        if 0 <= index < len(self.projektek):
            proj = self.projektek[index]
            uj_sor = proj["kesz_sor"] + lepes
            if uj_sor < 0:
                uj_sor = 0
            if uj_sor > proj["ossz_sor"]:
                uj_sor = proj["ossz_sor"]
            proj["kesz_sor"] = uj_sor
            self.adatok_mentese()

    def projekt_torlese(self, index):
        if 0 <= index < len(self.projektek):
            torolt = self.projektek.pop(index)
            self.adatok_mentese()
            return torolt
        return None

    def kesz_projektek_torlese(self):
        eredeti_db = len(self.projektek)
        self.projektek = [
            p for p in self.projektek
            if not (p["ossz_sor"] > 0 and p["kesz_sor"] >= p["ossz_sor"])
        ]
        torolt_db = eredeti_db - len(self.projektek)
        if torolt_db > 0:
            self.adatok_mentese()
        return torolt_db