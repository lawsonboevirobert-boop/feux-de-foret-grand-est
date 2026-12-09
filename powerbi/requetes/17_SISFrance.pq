// Table de faits (chargée) : les feux de végétation des SIS dans tous les départements, une ligne = un département et une année
// (2008-2024). Même fichier que InterventionsSIS, sans le filtre sur le Grand Est. C'est la seule série de départs de feu
// qui couvre toute la France et se compare d'une année à l'autre. Pas de détail de 2010 à 2013 (règle S2) : la case reste vide.
let
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "data\processed\interventions_sis.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    Colonnes = Table.SelectColumns(Source, {"annee", "departement", "feux_vegetation"}),
    Vides = Table.ReplaceValue(Colonnes, "", null, Replacer.ReplaceValue, {"feux_vegetation"}),
    Types = Table.TransformColumnTypes(Vides, {{"annee", Int64.Type}, {"departement", type text}, {"feux_vegetation", type number}}, "en-US"),
    Entiers = Table.TransformColumnTypes(Types, {{"feux_vegetation", Int64.Type}}),
    Renommer = Table.RenameColumns(Entiers, {{"annee", "Année"}, {"departement", "Code département"}, {"feux_vegetation", "Feux de végétation"}})
in
    Renommer
