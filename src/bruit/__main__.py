"""Référence, bruit et seuil d'alerte de chaque indicateur du jeu v0.

    python -m src.bruit

Lit la couche nettoyée (data/processed/), refait chaque indicateur saison par saison, cherche une tendance,
estime le bruit et lit la dernière saison connue contre sa référence. Écrit dans docs/analyse/bruit/ :
series.csv (les valeurs par saison), bruit.csv (une ligne par indicateur) et blocs.csv (moyennes par blocs de 5 ans).
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from ..h3 import regle
from . import calcul, series

RACINE = Path(__file__).resolve().parents[2]
PROPRE = RACINE / "data" / "processed"
SORTIE = RACINE / "docs" / "analyse" / "bruit"
CALAGE_FICHE = range(2017, 2023)   # le seuil fixe de la fiche du KPI principal (23,0), pour la tendance du FWI


def lire(nom, **kwargs):
    chemin = PROPRE / nom
    if not chemin.exists():
        sys.exit(f"{nom} introuvable dans data/processed : lancer d'abord `python -m src.nettoyage`")
    return pd.read_csv(chemin, dtype={"departement": str, "code_commune_2026": str}, **kwargs)


def indicateurs(jd, foret, feux):
    """(identifiant, indicateur, rôle, fiche, unité, historique, série). La série peut contenir une saison
    de plus que l'historique (2026) : elle n'entre pas dans le bruit, elle est lue contre sa référence."""
    fwi = regle.fwi_grand_est(jd, foret)
    fwi67 = jd[jd["departement"] == "67"].set_index("date")["fwi_moyen"]
    avec_2026 = series.saisons_avec_fwi(fwi, series.REGLE_Q4 + [2026])
    jours, avant_plafond = series.jours_q4(fwi, avec_2026)
    ha1 = feux["surface_parcourue_ha"] >= 1
    ecart, j_region, j_67 = series.ecart_67(feux, fwi, fwi67, series.BDIFF)
    seuil_fiche = regle.seuil_cale(fwi, CALAGE_FICHE)
    q4 = "2017-2025 (règle de Q4)"
    bdiff = "2020-2025 (saisie BDIFF)"
    b = series.BDIFF
    return [
        ("principal", "Taux de départs couverts (règle de Q4)", "KPI principal", "Lawson", "part", bdiff,
         series.taux_couverts(feux, jours, b)),
        ("ha1", "Feux de 1 ha ou plus couverts", "KPI secondaire", "Lawson", "part", bdiff,
         series.taux_couverts(feux, jours, b, masque=ha1)),
        ("secteurs", "Part des départs dans les 10 communes prioritaires", "KPI secondaire", "Firas", "part", bdiff,
         series.part_secteurs(feux)),
        ("ecart67", "Écart seuil propre / seuil régional (67)", "KPI secondaire", "Franck", "écart relatif", bdiff, ecart),
        ("involontaire", "Part involontaire parmi les causes connues", "KPI secondaire", "Denis", "part", bdiff,
         series.part_involontaire(feux)),
        ("jours", "Jours de renfort par saison (règle de Q4)", "garde-fou", "Lawson", "jours", q4 + ", 2026 lue",
         series.jours_par_saison(jours, avec_2026)),
        ("jours_avant_plafond", "Jours au-dessus du seuil recalé, avant le plafond", "garde-fou", "Lawson", "jours",
         q4 + ", 2026 lue", series.jours_par_saison(avant_plafond, avec_2026)),
        ("jours67_region", "Jours de renfort dans le 67, seuil régional", "garde-fou", "Franck", "jours", q4,
         series.jours_par_saison(j_region, series.REGLE_Q4)),
        ("jours67_propre", "Jours de renfort dans le 67, seuil propre", "garde-fou", "Franck", "jours", q4,
         series.jours_par_saison(j_67, series.REGLE_Q4)),
        ("precision", "Précision (jours de renfort avec au moins un départ)", "garde-fou", "Lawson", "part", bdiff,
         series.precision(feux, jours, b)),
        ("cause_renseignee", "Taux de cause renseignée", "garde-fou", "Denis", "part", bdiff,
         series.cause_renseignee(feux)),
        ("volume", "Nombre de départs (Grand Est)", "garde-fou commun", "groupe", "départs", bdiff,
         series.departs(feux)),
        ("hors_js", "Part des départs hors juin-septembre", "contexte", "groupe", "part", bdiff,
         series.hors_juin_septembre(feux)),
        ("ardennes", "Part des causes connues venant des Ardennes", "contexte", "Denis", "part", bdiff,
         series.part_ardennes(feux)),
        ("feux67", "Départs du 67 (numérateur des feux pour 10 000 ha)", "contexte", "Franck", "départs", bdiff,
         series.departs(feux, departement="67")),
        # pour la tendance : la saisie de la BDIFF, et la météo seule
        ("precision_2017", "Précision sur 2017-2025", "tendance (saisie)", "Lawson", "part", q4,
         series.precision(feux, jours)),
        ("depts", "Départements renseignés dans la BDIFF", "tendance (saisie)", "groupe", "départements",
         "2006-2025", series.departements_renseignes(jd)),
        ("jours_fwi_fixe", f"Jours au-dessus du FWI fixe de la fiche ({seuil_fiche:.1f})", "tendance (météo)", "groupe", "jours",
         "2006-2025, 2026 lue", series.jours_fwi_fixe(fwi, seuil_fiche, series.saisons_avec_fwi(fwi, series.TOUT + [2026]))),
    ]


def juger(serie, historique_max=2025):
    """Tendance, bruit, et la dernière saison lue contre sa référence."""
    hist = serie[serie["annee"] <= historique_max]
    b = calcul.bruit(hist)
    t = calcul.tendance(hist)
    lisibles = serie[serie["lisible"]].sort_values("annee")
    derniere = lisibles.iloc[-1] if len(lisibles) else None
    reference = lisibles.iloc[-2] if len(lisibles) > 1 else None
    ligne = {
        **b,
        "tendance_rho": t["rho"] if t else np.nan, "tendance_p": t["p"] if t else np.nan,
        "tendance": ("oui" if t["tendance"] else "non") if t else "trop peu de saisons",
        "derniere_saison": int(derniere["annee"]) if derniere is not None else np.nan,
        "derniere_valeur": float(derniere["valeur"]) if derniere is not None else np.nan,
        "reference_saison": int(reference["annee"]) if reference is not None else np.nan,
        "reference_valeur": float(reference["valeur"]) if reference is not None else np.nan,
    }
    if derniere is not None and reference is not None:
        ligne["lecture"] = calcul.lire(ligne["derniere_valeur"], ligne["reference_valeur"], b["bruit_max"])
    else:
        ligne["lecture"] = "non lisible"
    return ligne


def main():
    jd = lire("jour_departement.csv", parse_dates=["date"])
    foret = lire("foret_commune.csv")
    feux = lire("feux_travail.csv", parse_dates=["date"])

    toutes, resume, tous_blocs = [], [], []
    for ident, nom, role, fiche, unite, historique, serie in indicateurs(jd, foret, feux):
        toutes.append(serie.assign(indicateur=ident))
        resume.append({"indicateur": ident, "nom": nom, "role": role, "fiche": fiche, "unite": unite,
                       "historique": historique, **juger(serie)})
        if serie["annee"].min() <= 2006:
            tous_blocs.append(calcul.blocs(serie[serie["annee"] <= 2025]).assign(indicateur=ident))

    SORTIE.mkdir(parents=True, exist_ok=True)
    cols = ["indicateur", "annee", "numerateur", "denominateur", "valeur", "lisible"]
    pd.concat(toutes)[cols].round(4).to_csv(SORTIE / "series.csv", index=False)
    table = pd.DataFrame(resume)
    table.round(4).to_csv(SORTIE / "bruit.csv", index=False)
    pd.concat(tous_blocs)[["indicateur", "bloc", "moyenne", "saisons"]].round(2).to_csv(SORTIE / "blocs.csv", index=False)

    for _, l in table.iterrows():
        pct = 100 if l["unite"] in ("part", "écart relatif") else 1
        u = " pts" if pct == 100 else ""
        bruit = (f"bruit max {l['bruit_max'] * pct:6.1f}{u} ({l['pire']}), médian {l['bruit_median'] * pct:5.1f}{u}"
                 if l["statut"] == "estimé" else f"non estimable : {l['raison']}")
        tend = (f"tendance {l['tendance']} (rho {l['tendance_rho']:+.2f}, p {l['tendance_p']:.2g})"
                if l["tendance"] != "trop peu de saisons" else "tendance : trop peu de saisons")
        print(f"{l['indicateur']:20} {tend:42} {bruit}")
        if l["lecture"] != "non lisible":
            print(f"{'':20} {int(l['derniere_saison'])} : {l['derniere_valeur'] * pct:.1f} contre {l['reference_valeur'] * pct:.1f}"
                  f" en {int(l['reference_saison'])} -> {l['lecture']}")
    print()
    print(pd.read_csv(SORTIE / "blocs.csv").to_string(index=False))


if __name__ == "__main__":
    main()
