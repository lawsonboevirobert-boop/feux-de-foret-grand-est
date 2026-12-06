"""Nettoie les données brutes dans data/processed/.

    python -m src.nettoyage            # toutes les étapes déjà codées
    python -m src.nettoyage --bdiff data/raw/bdiff/mon_export.csv   # si plusieurs exports BDIFF

Dans l'ordre : le COG (communes et passage des anciens codes), la BDIFF (feux.csv), la Météo
des forêts, les interventions des SIS, le calendrier (fériés, vacances), les détections FIRMS 2026,
la BD Forêt (foret_commune.csv), la table commune -> maille (commune_maille.csv) et le FWI de
Copernicus (fwi_maille.csv). Puis, en dernier, les tables de travail (feux_travail.csv,
jour_departement.csv), qui croisent tout. Voir docs/pipeline/plan-nettoyage.md.

FIRMS et Copernicus sont optionnels (il faut une clé) : sans fichiers, on prévient et on continue.
Les contrôles passent par la barrière de src/qualite : s'arrête avec le code 1 si une règle
bloquante échoue (ou si un fichier brut manque, ou si son schéma n'est pas celui attendu).
"""

import argparse
import sys
from pathlib import Path

import pandas as pd

from ..qualite.__main__ import trouver_csv
from ..qualite.bdiff import lire_bdiff, regles_bdiff
from ..qualite.regles import QualiteBloquante, barriere, executer
from . import bd_foret, bdiff, calendrier, cog, commune_maille, copernicus, firms, interventions_sis, meteo_des_forets, tables
from .commun import REGION_GRAND_EST, SourceManquante, ecrire_csv, sortie_utf8


def afficher(rapport):
    """Une ligne par règle. Les colonnes sont lues par leur nom : ajouter une colonne au rapport ne casse rien."""
    for ligne in rapport.to_dict("records"):
        print(f"  {ligne['règle']} {ligne['résultat']} ({ligne['fautifs']}/{ligne['contrôlés']} fautifs, "
              f"{ligne['sévérité']}) : {ligne['portée']}")


def nettoyer_cog():
    print("[cog] communes et passage des anciens codes")
    communes, mouvements = cog.lire_cog()
    table = cog.table_communes(communes)
    passage = cog.table_passage(communes, mouvements)

    rapport = pd.concat([executer(table, cog.regles_communes()), executer(passage, cog.regles_passage())])
    afficher(rapport)
    alertes = barriere(rapport)  # lève QualiteBloquante avant d'écrire quoi que ce soit

    ecrire_csv(table, "communes.csv")
    ecrire_csv(passage, "passage_communes.csv")
    ecrire_csv(rapport, "rapport_qualite_cog.csv")
    grand_est = table[table["region"] == REGION_GRAND_EST]
    print(f"  communes.csv : {len(table)} communes, dont {len(grand_est)} dans le Grand Est")
    print(f"  passage_communes.csv : {len(passage)} codes, statuts {passage['statut'].str.split(' :').str[0].value_counts().to_dict()}")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return passage


def nettoyer_bdiff(passage, chemin=None):
    print("[bdiff] feux")
    brut, annees, departements = lire_bdiff(chemin or trouver_csv())  # B1 : schéma vérifié ici
    feux = bdiff.nettoyer_feux(brut, passage)

    rapport = pd.concat([executer(brut, regles_bdiff(annees, departements)), executer(feux, bdiff.regles_feux())])
    afficher(rapport)
    alertes = barriere(rapport)

    population = bdiff.population(feux, annees, departements)
    ecrire_csv(feux, "feux.csv")
    ecrire_csv(population, "bdiff_population.csv")
    ecrire_csv(rapport, "rapport_qualite_bdiff.csv")
    gardes = feux[~feux["doublon_probable"]]
    print(f"  feux.csv : {len(feux)} feux ({len(gardes)} hors doublons probables), "
          f"{len(departements)} départements, {annees[0]}-{annees[-1]}")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return feux, population


def nettoyer_meteo_des_forets():
    print("[mdf] niveaux de la Météo des forêts")
    table = meteo_des_forets.nettoyer_mdf(meteo_des_forets.lire_mdf())  # M1 : lecture selon l'année
    rapport = executer(table, meteo_des_forets.regles_mdf())
    afficher(rapport)
    alertes = barriere(rapport)

    gardes = table[~table["remplace"]].drop(columns="remplace")
    ecrire_csv(gardes, "meteo_des_forets.csv")
    ecrire_csv(rapport, "rapport_qualite_mdf.csv")
    print(f"  meteo_des_forets.csv : {len(gardes)} jours × départements, "
          f"du {gardes['date'].min()} au {gardes['date'].max()}, {gardes['departement'].nunique()} départements")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return gardes


def nettoyer_interventions_sis():
    print("[sis] interventions des SIS")
    table = interventions_sis.nettoyer_sis(interventions_sis.lire_sis())
    rapport = executer(table, interventions_sis.regles_sis())
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(table.drop(columns="illisible"), "interventions_sis.csv")
    ecrire_csv(rapport, "rapport_qualite_sis.csv")
    print(f"  interventions_sis.csv : {len(table)} lignes, {table['annee'].min()}-{table['annee'].max()}")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")


def nettoyer_calendrier():
    print("[calendrier] week-ends, jours fériés, vacances scolaires")
    table = calendrier.table_calendrier(calendrier.lire_feries(), calendrier.lire_scolaire())
    rapport = executer(table, calendrier.regles_calendrier())
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(table, "calendrier.csv")
    ecrire_csv(rapport, "rapport_qualite_calendrier.csv")
    print(f"  calendrier.csv : {len(table)} jours × départements, du {table['date'].min()} au {table['date'].max()}")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return table


def nettoyer_firms():
    """FIRMS est optionnel : il faut une clé personnelle pour le télécharger, et il ne sert qu'en indicateur 2026 (N5).

    Sans fichiers, on prévient et on continue : les colonnes satellite des tables de travail restent vides (pas 0).
    Renvoie la table commune × jour et le dernier jour téléchargé, ou (None, None).
    """
    print("[firms] détections satellite 2026")
    try:
        brut = firms.lire_firms()
    except SourceManquante as erreur:
        print(f"  ALERTE : {erreur}. Étape sautée, les colonnes satellite resteront vides (FIRMS demande une clé, voir .env.example)")
        return None, None
    points = firms.nettoyer_firms(brut, firms.lire_contours())
    table = firms.par_commune_jour(points)
    rapport = pd.concat([executer(points, firms.regles_points()), executer(table, firms.regles_commune_jour())])
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(table, "firms_commune_jour.csv")
    ecrire_csv(rapport, "rapport_qualite_firms.csv")
    print(f"  firms_commune_jour.csv : {len(table)} communes × jours, {int(points['garde'].sum())} détections gardées "
          f"sur {len(points)} ({int(points['hors_grand_est'].sum())} hors Grand Est, {int(points['source_fixe'].sum())} sources fixes)")
    jusqu_au = firms.lire_couverture()
    print(f"  téléchargé jusqu'au : {jusqu_au or 'inconnu (relancer la récupération firms)'}")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return table, jusqu_au


def nettoyer_bd_foret():
    print("[bdforet] surface de forêt et part de résineux par commune (1 à 2 minutes)")
    foret = bd_foret.preparer(bd_foret.lire_bd_foret())  # répare les géométries invalides (D1)
    contours = firms.lire_contours()
    table = bd_foret.foret_par_commune(foret, contours)
    rapport = pd.concat([executer(foret, bd_foret.regles_polygones()), executer(table, bd_foret.regles_communes(len(contours)))])
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(table, "foret_commune.csv")
    ecrire_csv(rapport, "rapport_qualite_bd_foret.csv")
    print(f"  foret_commune.csv : {len(table)} communes, {table['surface_foret_ha'].sum():.0f} ha de forêt")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return table


def nettoyer_commune_maille():
    print("[maille] table commune -> maille Copernicus")
    contours = firms.lire_contours()
    table = commune_maille.commune_maille(contours)
    rapport = executer(table, commune_maille.regles_commune_maille(len(contours)))
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(table, "commune_maille.csv")
    ecrire_csv(rapport, "rapport_qualite_commune_maille.csv")
    nb_mailles = len(table[["latitude", "longitude"]].drop_duplicates())
    print(f"  commune_maille.csv : {len(table)} communes dans {nb_mailles} mailles")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return table


def nettoyer_copernicus(maille, foret):
    """FWI de Copernicus (étape 5). Optionnel comme FIRMS : sans fichiers (il faut une clé), on prévient
    et on continue, les colonnes FWI de jour_departement.csv restent vides. Renvoie (fwi par département, jours couverts).
    """
    print("[copernicus] FWI par maille et par département")
    try:
        fichiers = copernicus.lire_fichiers()
    except SourceManquante as erreur:
        print(f"  ALERTE : {erreur}. Étape sautée, les colonnes FWI resteront vides (Copernicus demande une clé, voir .env.example)")
        return None, ()
    fwi_maille = copernicus.lire_fwi(fichiers)  # F0 : variable fwinx vérifiée à la lecture
    rapport = executer(fwi_maille, copernicus.regles_fwi(maille))
    afficher(rapport)
    alertes = barriere(rapport)

    fwi_dep = copernicus.fwi_departement(fwi_maille, maille, foret)
    ecrire_csv(fwi_maille, "fwi_maille.csv")
    ecrire_csv(rapport, "rapport_qualite_copernicus.csv")
    print(f"  fwi_maille.csv : {len(fwi_maille)} jours × mailles, du {fwi_maille['date'].min()} au {fwi_maille['date'].max()}, "
          f"{len(fichiers)} fichiers")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")
    return fwi_dep, fwi_maille["date"].unique()


def construire_tables(feux, population, mdf, cal, firms_jour, firms_jusqu_au, fwi_dep=None, jours_fwi=()):
    print("[tables] tables de travail")
    travail = tables.feux_travail(feux, cal)
    jours = tables.jour_departement(cal, feux, population, mdf, firms_jour, firms_jusqu_au, fwi_dep)
    rapport = pd.concat([
        executer(travail, tables.regles_feux_travail(int((~feux["doublon_probable"]).sum()))),
        executer(jours, tables.regles_jour_departement(feux, len(cal), jours_fwi)),
    ])
    afficher(rapport)
    alertes = barriere(rapport)

    ecrire_csv(travail, "feux_travail.csv")
    ecrire_csv(jours, "jour_departement.csv")
    ecrire_csv(rapport, "rapport_qualite_tables.csv")
    print(f"  feux_travail.csv : {len(travail)} feux ; jour_departement.csv : {len(jours)} jours × départements")
    print(f"  barrière passée, alertes : {', '.join(alertes) or 'aucune'}")


def lire_arguments(argv=None):
    parser = argparse.ArgumentParser(description="Nettoie les données brutes dans data/processed/.")
    parser.add_argument(
        "--bdiff", type=Path,
        help="l'export CSV de la BDIFF à prendre, s'il y en a plusieurs sous data/raw/bdiff/ (par défaut : le seul qui s'y trouve)",
    )
    args = parser.parse_args(argv)
    if args.bdiff and not args.bdiff.is_file():
        parser.error(f"--bdiff : fichier introuvable : {args.bdiff}")
    return args


def main(argv=None):
    sortie_utf8()
    args = lire_arguments(argv)
    try:
        passage = nettoyer_cog()
        feux, population = nettoyer_bdiff(passage, args.bdiff)
        mdf = nettoyer_meteo_des_forets()
        nettoyer_interventions_sis()
        cal = nettoyer_calendrier()
        firms_jour, firms_jusqu_au = nettoyer_firms()
        foret = nettoyer_bd_foret()
        maille = nettoyer_commune_maille()
        fwi_dep, jours_fwi = nettoyer_copernicus(maille, foret)
        # en dernier : les tables de travail croisent tout, FWI compris
        construire_tables(feux, population, mdf, cal, firms_jour, firms_jusqu_au, fwi_dep, jours_fwi)
    except (QualiteBloquante, SourceManquante, ValueError) as erreur:
        print(f"ARRET : {erreur}")
        sys.exit(1)


if __name__ == "__main__":
    main()
