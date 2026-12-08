"""Chaque indicateur du jeu v0, saison par saison, calculé comme dans sa fiche (kpi/02) sur la couche nettoyée.

Une série a une ligne par saison : annee, numerateur, denominateur, valeur, lisible.
Pour un taux, la valeur est une part (0 à 1) et la saison est lisible si le dénominateur atteint le plancher de 20.
Pour un compte (jours, départs), la valeur est le compte et toutes les saisons de l'historique sont lisibles.
"""

import numpy as np
import pandas as pd

from ..h3 import regle
from ..marges import robustesse
from ..marges.__main__ import SECTEURS_2020_2023
from ..q4 import regles
from .calcul import PLANCHER

# Historiques retenus (journal des décisions du dossier KPI, 08/12)
BDIFF = list(range(2020, 2026))   # au moins 5 départements renseignés chaque année ; avant 2020, 1 à 5
REGLE_Q4 = robustesse.TEST        # 2017-2025 : les saisons où la règle de Q4 est jugée sans avoir vu la saison
TOUT = list(range(2006, 2026))    # pour montrer le changement de saisie, et la tendance du FWI
CALAGE_FRANCK = range(2006, 2017)


def taux(annees, num, den):
    """Une série de taux : `num` et `den` sont des Series indexées par année."""
    num = num.reindex(annees).fillna(0)
    den = den.reindex(annees).fillna(0)
    return pd.DataFrame({"annee": annees, "numerateur": num.to_numpy(), "denominateur": den.to_numpy(),
                         "valeur": np.where(den.to_numpy() > 0, num.to_numpy() / np.maximum(den.to_numpy(), 1), np.nan),
                         "lisible": den.to_numpy() >= PLANCHER})


def compte(annees, valeurs):
    valeurs = valeurs.reindex(annees).fillna(0)
    return pd.DataFrame({"annee": annees, "numerateur": valeurs.to_numpy(), "denominateur": np.nan,
                         "valeur": valeurs.to_numpy().astype(float), "lisible": True})


def par_annee(feux, masque=None):
    f = feux if masque is None else feux[masque]
    return f.groupby(f["date"].dt.year).size()


# ---------- KPI principal et ses garde-fous : la règle de Q4 ----------

def jours_q4(fwi, test=REGLE_Q4):
    """Les jours de renfort de la règle de Q4, et les jours où le seuil recalé est dépassé avant le plafond."""
    r = regles.regles(fwi, robustesse.CALAGE, test, robustesse.BUDGET)
    return pd.DatetimeIndex(r["seuil recalé avec plafond"][0]), pd.DatetimeIndex(r["seuil recalé chaque saison"][0])


def taux_couverts(feux, jours, annees=REGLE_Q4, masque=None):
    f = feux if masque is None else feux[masque]
    couverts = f[f["date"].isin(jours)]
    return taux(annees, par_annee(couverts), par_annee(f))


def saisons_avec_fwi(fwi, annees):
    """Les saisons où le FWI existe au moins un jour de mars à octobre. Sans le fichier FWI d'une année (2026
    sur une machine qui ne l'a pas téléchargé), la saison n'est pas lue : sinon elle sortirait à 0 jour."""
    f = fwi.dropna()
    presentes = set(f[regle.en_saison(f.index)].index.year)
    return [a for a in annees if a in presentes]


def jours_par_saison(jours, annees):
    jours = pd.DatetimeIndex(jours)
    return compte(annees, pd.Series(jours.year).value_counts())


def precision(feux, jours, annees=REGLE_Q4):
    jours = pd.DatetimeIndex(jours)
    avec_feu = jours[jours.isin(feux["date"])]
    return taux(annees, pd.Series(avec_feu.year).value_counts(), pd.Series(jours.year).value_counts())


# ---------- les autres fiches ----------

def part_secteurs(feux, annees=BDIFF):
    """Firas : part des départs du 67, de mars à octobre, dans les 10 communes prioritaires classées sur 2020-2023."""
    f67 = feux[(feux["departement"] == "67") & feux["date"].dt.month.between(3, 10)]
    dans = f67[f67["code_commune_2026"].isin(SECTEURS_2020_2023)]
    return taux(annees, par_annee(dans), par_annee(f67))


def ecart_67(feux, fwi, fwi67, annees=BDIFF):
    """Franck : écart relatif de départs du 67 couverts, seuil propre contre seuil régional, saison par saison.
    Le dénominateur (pour le plancher) est le nombre de départs couverts par le seuil régional.
    Les jours de renfort, qui ne dépendent que du FWI, sont rendus pour toutes les saisons de test de la fiche."""
    j_region = regle.jours_de_renfort(fwi, regle.seuil_cale(fwi, CALAGE_FRANCK), REGLE_Q4)
    j_67 = regle.jours_de_renfort(fwi67, regle.seuil_cale(fwi67, CALAGE_FRANCK), REGLE_Q4)
    t67 = feux[feux["departement"] == "67"]
    a = par_annee(t67[t67["date"].isin(j_region)]).reindex(annees).fillna(0)
    b = par_annee(t67[t67["date"].isin(j_67)]).reindex(annees).fillna(0)
    return pd.DataFrame({"annee": annees, "numerateur": (b - a).to_numpy(), "denominateur": a.to_numpy(),
                         "valeur": np.where(a > 0, (b - a) / np.maximum(a, 1), np.nan),
                         "lisible": a.to_numpy() >= PLANCHER}), j_region, j_67


def connues(feux):
    return feux["cause"].notna() & (feux["cause"] != "inconnue")


def part_involontaire(feux, annees=BDIFF):
    """Denis : part involontaire parmi les causes connues, Grand Est, année entière."""
    c = feux[connues(feux)]
    return taux(annees, par_annee(c[c["cause"].str.startswith("Involontaire")]), par_annee(c))


def cause_renseignee(feux, annees=BDIFF):
    return taux(annees, par_annee(feux, connues(feux)), par_annee(feux))


def hors_juin_septembre(feux, annees=BDIFF):
    return taux(annees, par_annee(feux, ~feux["date"].dt.month.between(6, 9)), par_annee(feux))


def part_ardennes(feux, annees=BDIFF):
    c = feux[connues(feux)]
    return taux(annees, par_annee(c[c["departement"] == "08"]), par_annee(c))


def departs(feux, annees=BDIFF, departement=None):
    """Départs par an (Grand Est, ou un département). Lisible à partir de 20 départs, comme un taux."""
    f = feux if departement is None else feux[feux["departement"] == departement]
    s = compte(annees, par_annee(f))
    s["lisible"] = s["valeur"] >= PLANCHER
    return s


def departements_renseignes(jour_departement, annees=TOUT):
    """Combien de départements ont des feux saisis dans la BDIFF, chaque année : mesure la saisie, pas les feux."""
    jd = jour_departement[jour_departement["statut_bdiff"] == "renseigné"]
    return compte(annees, jd.groupby(jd["date"].dt.year)["departement"].nunique())


def jours_fwi_fixe(fwi, seuil, annees=TOUT):
    """Jours de mars à octobre où le FWI du Grand Est dépasse un seuil fixe : la météo seule, sans la saisie."""
    return jours_par_saison(regle.jours_de_renfort(fwi, seuil, annees), annees)
