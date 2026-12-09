// Table de faits (chargée, reliée à rien) : les 4 règles de renfort comparées sur 2017-2025, Grand Est.
// Lue dans docs\analyse\q4\resultats.csv (python -m src.q4, #103), budget de 20 jours par saison.
// Une ligne = une règle : départs couverts, jours de renfort, jours de la saison la plus chargée, saisons au-dessus du budget.
let
    Source = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "docs\analyse\q4\resultats.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    Colonnes = Table.SelectColumns(Source, {"budget", "regle", "zone", "departs", "couverts", "taux", "jours",
        "gain_sur_le_hasard", "jours_max_saison", "saisons_au_dessus_du_budget"}),
    Types = Table.TransformColumnTypes(Colonnes, {{"budget", Int64.Type}, {"regle", type text}, {"zone", type text},
        {"departs", Int64.Type}, {"couverts", Int64.Type}, {"taux", type number}, {"jours", Int64.Type},
        {"gain_sur_le_hasard", type number}, {"jours_max_saison", Int64.Type}, {"saisons_au_dessus_du_budget", Int64.Type}}, "en-US"),
    // le Bas-Rhin seul (« 67 (information) ») a trop peu de départs pour départager les règles
    Budget20 = Table.SelectRows(Types, each [budget] = 20 and [zone] = "Grand Est"),
    SansFiltres = Table.RemoveColumns(Budget20, {"budget", "zone"}),
    Ordre = Table.AddColumn(SansFiltres, "Ordre règle", each
        if [regle] = "seuil fixe" then 1
        else if [regle] = "seuil recalé chaque saison" then 2
        else if [regle] = "seuil fixe avec plafond" then 3
        else 4, Int64.Type),
    Renommer = Table.RenameColumns(Ordre, {{"regle", "Règle"}, {"departs", "Départs"}, {"couverts", "Départs couverts"},
        {"taux", "Part couverte"}, {"jours", "Jours de renfort"}, {"gain_sur_le_hasard", "Gain sur le hasard"},
        {"jours_max_saison", "Jours au plus par saison"}, {"saisons_au_dessus_du_budget", "Saisons au-dessus du budget"}})
in
    Renommer
