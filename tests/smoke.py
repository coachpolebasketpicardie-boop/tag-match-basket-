"""Test de fumée : charge l'application, tague au banc, vérifie stats, rapport, scouting et sauvegarde.
Usage : python3 tests/smoke.py   (pip install playwright && playwright install chromium)"""
import os, sys, json, tempfile
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "file://" + os.path.join(ROOT, "index.html")

def main():
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 900}, accept_downloads=True)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL + "#banc"); pg.wait_for_timeout(400)
        pg.click("#btnNew"); pg.fill("#newName", "Test"); pg.click("#newForm button[type=submit]"); pg.wait_for_timeout(200)
        labels = pg.evaluate("buttons().map(b => b.label)")
        pg.click("#btnSync")
        for lbl, pl in [("Passe décisive", "7"), ("2 pts réussi", "7"), ("Perte de balle", "5"), ("Faute évitable", "5")]:
            pg.click(f'[data-player="{pl}"]'); pg.click(f'[data-pad="{labels.index(lbl)}"]'); pg.wait_for_timeout(50)
        pg.click("#btnPhase"); pg.click("#phaseGo")
        assert pg.evaluate("cur().period") == "QT2", "changement de quart-temps"
        pg.evaluate("location.hash = '#stats'"); pg.wait_for_timeout(200)
        assert "1 passes décisives" in pg.inner_text("#tiles") or "1 passe" in pg.inner_text("#tiles"), "tuile ballon"
        pg.evaluate("location.hash = '#rapport'"); pg.wait_for_timeout(200)
        assert pg.locator("#rTiles .tile").count() == 4, "4 tuiles du rapport"
        pg.evaluate("location.hash = '#reglages'"); pg.wait_for_timeout(200)
        with pg.expect_download() as dl:
            pg.click("#fullExp")
        data = json.load(open(dl.value.path()))
        assert data["app"] == "tag-match-basket" and any(m["name"] == "Test" for m in data["matches"].values()), "sauvegarde complète"
        b.close()
    if errs:
        print("Erreurs JavaScript :", errs); sys.exit(1)
    print("OK")

if __name__ == "__main__":
    main()
