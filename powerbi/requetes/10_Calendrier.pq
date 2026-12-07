// Dimension (chargée) : dim_date, un jour par ligne de 2006 à 2026, avec le FWI moyen du Grand Est du jour.
// FWI du Grand Est : le FWI de chaque département (fwi_moyen, déjà pondéré par la forêt de ses communes),
// pondéré par la forêt du département. C'est le calcul de fwi_grand_est dans src/h3/regle.py (#99).
// Vide à partir de septembre 2026 : Copernicus n'a pas encore publié ces jours-là.
let
    Source = LireEtoile("dim_date"),
    Types = Table.TransformColumnTypes(Source, {
        {"date", type date}, {"annee", Int64.Type}, {"mois", Int64.Type}, {"nom_mois", type text},
        {"jour_semaine", type text}, {"week_end", type text}, {"saison", type text}
    }, "en-US"),
    Renommer = Table.RenameColumns(Types, {
        {"date", "Date"}, {"annee", "Année"}, {"mois", "N° Mois"}, {"nom_mois", "Mois"}, {"jour_semaine", "Jour de la semaine"}
    }),
    AjoutWeekEnd = Table.AddColumn(Renommer, "Week-end", each if [week_end] = "True" then "Week-end" else "Semaine", type text),
    AjoutSaison = Table.AddColumn(AjoutWeekEnd, "Saison des feux", each if [saison] = "True" then "Mars à octobre" else "Novembre à février", type text),
    AjoutPeriode = Table.AddColumn(AjoutSaison, "Période Météo des forêts", each
        if [#"N° Mois"] >= 6 and [#"N° Mois"] <= 9 then "Juin à septembre" else "Hors publication", type text),

    // la forêt de chaque département, somme de dim_commune
    Communes = Table.TransformColumnTypes(Table.SelectColumns(LireEtoile("dim_commune"), {"departement", "surface_foret_ha"}),
        {{"surface_foret_ha", type number}}, "en-US"),
    Foret = Table.Group(Communes, {"departement"}, {{"Forêt", each List.Sum([surface_foret_ha]), type number}}),
    AvecFwi = Table.SelectRows(JoursDepartement, each [FWI moyen] <> null),
    AvecForet = Table.ExpandTableColumn(
        Table.NestedJoin(AvecFwi, {"Code département"}, Foret, {"departement"}, "F", JoinKind.Inner), "F", {"Forêt"}),
    ParJour = Table.Group(AvecForet, {"Date"}, {{"FWI Grand Est",
        each List.Sum(List.Transform(Table.ToRecords(_), (l) => l[FWI moyen] * l[Forêt])) / List.Sum([Forêt]), type number}}),
    Fusion = Table.NestedJoin(AjoutPeriode, {"Date"}, ParJour, {"Date"}, "Fwi", JoinKind.LeftOuter),
    AjoutFwi = Table.ExpandTableColumn(Fusion, "Fwi", {"FWI Grand Est"}),
    Final = Table.SelectColumns(AjoutFwi, {
        "Date", "Année", "N° Mois", "Mois", "Jour de la semaine", "Week-end", "Saison des feux",
        "Période Météo des forêts", "FWI Grand Est"
    })
in
    Final
