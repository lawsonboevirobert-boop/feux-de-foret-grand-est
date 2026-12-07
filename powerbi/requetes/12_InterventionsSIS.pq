// Table de faits (chargée) : les feux de végétation des statistiques des SIS, une ligne = un département et une année.
// C'est la source qui se compare d'une année à l'autre (tous les départements chaque année), contrairement à la BDIFF.
// Lue dans data\processed\interventions_sis.csv, déjà nettoyée par le pipeline : pas de détail de 2010 à 2013 (règle S2),
// la case reste vide, jamais 0.
let
    GrandEst = {"08", "10", "51", "52", "54", "55", "57", "67", "68", "88"},
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "data\processed\interventions_sis.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    SeulementGrandEst = Table.SelectRows(Source, each List.Contains(GrandEst, [departement])),
    Colonnes = Table.SelectColumns(SeulementGrandEst, {"annee", "departement", "feux_vegetation"}),
    Vides = Table.ReplaceValue(Colonnes, "", null, Replacer.ReplaceValue, {"feux_vegetation"}),
    Types = Table.TransformColumnTypes(Vides, {{"annee", Int64.Type}, {"departement", type text}, {"feux_vegetation", type number}}, "en-US"),
    Entiers = Table.TransformColumnTypes(Types, {{"feux_vegetation", Int64.Type}}),
    Renommer = Table.RenameColumns(Entiers, {{"annee", "Année"}, {"departement", "Code département"}, {"feux_vegetation", "Feux de végétation"}})
in
    Renommer
