// Dimension (chargée) : dim_departement, les 10 départements du Grand Est.
let
    Source = Table.SelectColumns(LireEtoile("dim_departement"), {"departement", "nom"}),
    Renommer = Table.RenameColumns(Source, {{"departement", "Code département"}, {"nom", "Département"}}),
    // pour la carte : Power BI place mieux un lieu écrit en entier
    AjoutLieu = Table.AddColumn(Renommer, "Lieu", each [Département] & ", France", type text),
    Types = Table.TransformColumnTypes(AjoutLieu, {{"Code département", type text}, {"Département", type text}})
in
    Types
