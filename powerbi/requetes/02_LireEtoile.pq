// Fonction (non chargée) : lit une table du modèle en étoile du pipeline (#76), dans data\processed\etoile\.
// Avant d'ouvrir le rapport : python -m src.nettoyage, puis python -m src.etoile.
// Tout est lu en texte ; chaque requête met ses types avec la culture "en-US", car le pipeline
// écrit les nombres avec un point (1.5) : en français, Power BI lirait 15.
(nom as text) as table =>
let
    Source = Csv.Document(
        File.Contents(DossierProjet & "data\processed\etoile\" & nom & ".csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    EnTetes = Table.PromoteHeaders(Source, [PromoteAllScalars = true])
in
    EnTetes
