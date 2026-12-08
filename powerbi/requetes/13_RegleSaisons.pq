// Table de faits (chargée, reliée à rien) : la règle recommandée pour le renfort, saison par saison.
// Lue dans docs\analyse\q4\jours-par-saison.csv (python -m src.q4, #103), budget de 20 jours par saison.
// Une ligne = une règle et une saison, 2017-2025, Grand Est : jours de renfort, départs et départs couverts.
// À retrouver pour « seuil recalé avec plafond » : 131 jours, 97 départs couverts sur 614 (docs/analyse/q4/resultats.md).
let
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "docs\analyse\q4\jours-par-saison.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    Types = Table.TransformColumnTypes(Source, {{"budget", Int64.Type}, {"regle", type text}, {"saison", Int64.Type},
        {"seuil", type number}, {"jours", Int64.Type}, {"departs", Int64.Type}, {"couverts", Int64.Type}}, "en-US"),
    Budget20 = Table.SelectRows(Types, each [budget] = 20),
    Colonnes = Table.RemoveColumns(Budget20, {"budget"}),
    // l'ordre des règles dans les visuels : de la règle actuelle (seuil fixe) à la règle recommandée
    Ordre = Table.AddColumn(Colonnes, "Ordre règle", each
        if [regle] = "seuil fixe" then 1
        else if [regle] = "seuil recalé chaque saison" then 2
        else if [regle] = "seuil fixe avec plafond" then 3
        else 4, Int64.Type),
    Renommer = Table.RenameColumns(Ordre, {{"regle", "Règle"}, {"saison", "Saison"}, {"seuil", "Seuil de FWI"},
        {"jours", "Jours de renfort"}, {"departs", "Départs"}, {"couverts", "Départs couverts"}})
in
    Renommer
