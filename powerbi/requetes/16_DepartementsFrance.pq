// Dimension (chargée) : les 101 départements français, lus dans le COG 2026 de l'INSEE (data\raw\cog\v_departement_2026.csv).
// Sert à la page France : comparer le Grand Est et le Bas-Rhin au reste du territoire.
// Région vaut "Grand Est" (code 44) ou "Reste de la France". Les cartes sont dessinées par région : la colonne Lieu
// ("Grand Est, France") est géocodée de façon fiable, alors que les noms de départements ne le sont qu'à moitié.
// Lieu reste vide pour l'outre-mer : sinon la carte dézoome sur le monde entier.
let
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "data\raw\cog\v_departement_2026.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    Colonnes = Table.SelectColumns(Source, {"DEP", "REG", "LIBELLE"}),
    Renommer = Table.RenameColumns(Colonnes, {{"DEP", "Code département"}, {"LIBELLE", "Département"}}),
    AjoutRegion = Table.AddColumn(Renommer, "Région", each if [REG] = "44" then "Grand Est" else "Reste de la France", type text),
    Regions = [#"11"="Île-de-France", #"24"="Centre-Val de Loire", #"27"="Bourgogne-Franche-Comté", #"28"="Normandie", #"32"="Hauts-de-France", #"44"="Grand Est", #"52"="Pays de la Loire", #"53"="Bretagne", #"75"="Nouvelle-Aquitaine", #"76"="Occitanie", #"84"="Auvergne-Rhône-Alpes", #"93"="Provence-Alpes-Côte d'Azur", #"94"="Corse"],
    AjoutNom = Table.AddColumn(AjoutRegion, "Nom de la région", each Record.FieldOrDefault(Regions, [REG], "Outre-mer"), type text),
    AjoutLieu = Table.AddColumn(AjoutNom, "Lieu", each if [Nom de la région] = "Outre-mer" then null else [Nom de la région] & ", France", type text),
    Final = Table.SelectColumns(AjoutLieu, {"Code département", "Département", "Région", "Nom de la région", "Lieu"}),
    Types = Table.TransformColumnTypes(Final, {{"Code département", type text}, {"Département", type text}})
in
    Types
