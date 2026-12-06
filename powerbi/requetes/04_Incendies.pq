// Table de faits (chargée) : fait_feu, une ligne = un feu. 735 feux : le pipeline a déjà retiré
// le doublon de Haguenau (règle B3) et mis « inconnue » quand la cause est vide (règle B9).
// On ajoute le niveau de la Météo des forêts du jour du feu, dans son département
// (vide si le feu est parti hors de la période de publication, ou avant juin 2024).
let
    // minimisation (regles.md, partie 4) : ni le code commune d'origine, ni la date de chargement
    Source = Table.SelectColumns(LireEtoile("fait_feu"),
        {"date", "departement", "code_commune_2026", "cause", "surface_parcourue_ha", "surface_foret_ha"}),
    Vides = Table.ReplaceValue(Source, "", null, Replacer.ReplaceValue, {"surface_parcourue_ha", "surface_foret_ha"}),
    // même libellé que la dimension Causes : « Non renseignée »
    Libelle = Table.ReplaceValue(Vides, "inconnue", "Non renseignée", Replacer.ReplaceValue, {"cause"}),
    Types = Table.TransformColumnTypes(Libelle, {
        {"date", type date}, {"departement", type text}, {"code_commune_2026", type text}, {"cause", type text},
        {"surface_parcourue_ha", type number}, {"surface_foret_ha", type number}
    }, "en-US"),
    Renommer = Table.RenameColumns(Types, {
        {"date", "Date"}, {"departement", "Code département"}, {"code_commune_2026", "Code commune"},
        {"cause", "Cause"}, {"surface_parcourue_ha", "Surface (ha)"}, {"surface_foret_ha", "Surface forêt (ha)"}
    }),
    AjoutAnnee = Table.AddColumn(Renommer, "Année", each Date.Year([Date]), Int64.Type),
    Publies = Table.SelectRows(JoursDepartement, each [Niveau] <> null),
    Fusion = Table.NestedJoin(AjoutAnnee, {"Date", "Code département"}, Publies, {"Date", "Code département"}, "Jour", JoinKind.LeftOuter),
    AjoutNiveau = Table.ExpandTableColumn(Fusion, "Jour", {"Niveau"}, {"Niveau Météo des forêts"}),
    // le même niveau en libellé, pour les graphiques : « 2 - modéré », avec les libellés de dim_niveau
    Niveaux = LireEtoile("dim_niveau"),
    Libelles = Record.FromList(Niveaux[libelle], Niveaux[niveau]),
    AjoutLibelle = Table.AddColumn(AjoutNiveau, "Niveau du jour", each
        if [Niveau Météo des forêts] = null then "Pas de bulletin"
        else Text.From([Niveau Météo des forêts]) & " - " & Record.Field(Libelles, Text.From([Niveau Météo des forêts])),
        type text),
    Final = Table.SelectColumns(AjoutLibelle, {
        "Année", "Date", "Code département", "Code commune", "Surface (ha)", "Surface forêt (ha)", "Cause",
        "Niveau Météo des forêts", "Niveau du jour"
    })
in
    Final
