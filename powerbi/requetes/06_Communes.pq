// Dimension (chargée) : dim_commune, les 5 115 communes du Grand Est au COG 2026.
// Le pipeline ne garde que le code (minimisation) : le nom vient du COG, seulement pour l'affichage.
let
    // les 10 secteurs prioritaires du 67 classés sur 2020-2023, mesurés sur 2024-2025 (fiche de Firas, kpi/02)
    Secteurs2020a2023 = {"67180", "67482", "67291", "67377", "67254", "67436", "67003", "67522", "67544", "67179"},
    // la liste pour 2027, classée sur les départs de mars à octobre 2020-2025 (réponse au SDIS, partie 2)
    Liste2027 = {"67180", "67482", "67291", "67377", "67324", "67254", "67437", "67436", "67003", "67122"},
    Source = Table.SelectColumns(LireEtoile("dim_commune"),
        {"code_commune_2026", "departement", "surface_commune_ha", "surface_foret_ha", "part_resineux"}),
    // part de résineux vide : commune sans forêt
    Vides = Table.ReplaceValue(Source, "", null, Replacer.ReplaceValue, {"part_resineux"}),
    Types = Table.TransformColumnTypes(Vides, {
        {"code_commune_2026", type text}, {"departement", type text}, {"surface_commune_ha", type number},
        {"surface_foret_ha", type number}, {"part_resineux", type number}
    }, "en-US"),
    Renommer = Table.RenameColumns(Types, {
        {"code_commune_2026", "Code commune"}, {"departement", "Code département"}, {"surface_commune_ha", "Surface (ha)"},
        {"surface_foret_ha", "Surface forêt (ha)"}, {"part_resineux", "Part de résineux"}
    }),
    Cog = Table.PromoteHeaders(Csv.Document(
        File.Contents(DossierProjet & "data\raw\cog\v_commune_2026.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ), [PromoteAllScalars = true]),
    // seulement les communes (sinon des codes en double à cause des communes déléguées)
    Noms = Table.SelectColumns(Table.SelectRows(Cog, each [TYPECOM] = "COM"), {"COM", "LIBELLE"}),
    Fusion = Table.NestedJoin(Renommer, {"Code commune"}, Noms, {"COM"}, "Cog", JoinKind.LeftOuter),
    AjoutNom = Table.ExpandTableColumn(Fusion, "Cog", {"LIBELLE"}, {"Commune"}),
    AjoutPrioritaire = Table.AddColumn(AjoutNom, "Secteur prioritaire 67", each List.Contains(Secteurs2020a2023, [Code commune]), type logical),
    AjoutListe2027 = Table.AddColumn(AjoutPrioritaire, "Liste 2027", each List.Contains(Liste2027, [Code commune]), type logical),
    // les mêmes en texte pour les tableaux : « oui » ou « non »
    AjoutTexteSecteur = Table.AddColumn(AjoutListe2027, "Secteur 2020-2023", each if [Secteur prioritaire 67] then "oui" else "non", type text),
    AjoutTexteListe = Table.AddColumn(AjoutTexteSecteur, "Dans la liste 2027", each if [Liste 2027] then "oui" else "non", type text),
    Final = Table.TransformColumnTypes(AjoutTexteListe, {{"Commune", type text}})
in
    Final
