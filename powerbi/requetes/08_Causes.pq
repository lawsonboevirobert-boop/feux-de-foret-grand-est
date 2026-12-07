// Dimension (chargée) : dim_cause, une ligne par cause de la BDIFF (« inconnue » quand elle est vide, règle B9).
let
    Source = Table.SelectColumns(LireEtoile("dim_cause"), {"cause", "origine"}),
    // à l'affichage, « Non renseignée » plutôt que « inconnue » : la cause existe, elle n'a pas été saisie
    Libelle = Table.ReplaceValue(Source, "inconnue", "Non renseignée", Replacer.ReplaceValue, {"cause", "origine"}),
    Renommer = Table.RenameColumns(Libelle, {{"cause", "Cause"}, {"origine", "Origine"}}),
    AjoutConnue = Table.AddColumn(Renommer, "Cause connue", each [Cause] <> "Non renseignée", type logical),
    // les leviers de la fiche de Denis : les deux causes involontaires ensemble
    AjoutFamille = Table.AddColumn(AjoutConnue, "Famille", each
        if Text.StartsWith([Cause], "Involontaire") then "Involontaire" else [Cause], type text),
    Types = Table.TransformColumnTypes(AjoutFamille, {{"Cause", type text}, {"Origine", type text}})
in
    Types
