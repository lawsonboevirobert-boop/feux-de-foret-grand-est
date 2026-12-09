// Table de faits (chargée) : le niveau de la Météo des forêts dans les 96 départements où il est publié,
// un jour x un département, de juin à septembre 2024-2026 (la même période que le reste du projet).
// Lue dans data\processed\meteo_des_forets.csv, déjà nettoyée par le pipeline.
let
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "data\processed\meteo_des_forets.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    Colonnes = Table.SelectColumns(Source, {"date", "departement", "niveau"}),
    Types = Table.TransformColumnTypes(Colonnes, {{"date", type date}, {"departement", type text}, {"niveau", Int64.Type}}, "en-US"),
    JuinSeptembre = Table.SelectRows(Types, each Date.Month([date]) >= 6 and Date.Month([date]) <= 9),
    AjoutAnnee = Table.AddColumn(JuinSeptembre, "Saison", each Date.Year([date]), Int64.Type),
    Renommer = Table.RenameColumns(AjoutAnnee, {{"date", "Date"}, {"departement", "Code département"}, {"niveau", "Niveau"}})
in
    Renommer
