// Requête intermédiaire (non chargée) : fait_jour_departement, une ligne = un jour x un département, 2006-2026.
// Elle sert à MeteoForets (les jours où le bulletin est publié), au niveau du jour de chaque feu
// et au FWI du Grand Est dans Calendrier.
let
    Source = LireEtoile("fait_jour_departement"),
    Colonnes = Table.SelectColumns(Source, {"date", "departement", "niveau", "statut_bdiff", "nb_feux", "fwi_moyen"}),
    // une case vide reste vide (jamais 0) : pas de bulletin, année non renseignée (règle P1), ou FWI pas encore publié
    Vides = Table.ReplaceValue(Colonnes, "", null, Replacer.ReplaceValue, {"niveau", "nb_feux", "fwi_moyen"}),
    Types = Table.TransformColumnTypes(Vides, {
        {"date", type date}, {"departement", type text}, {"niveau", Int64.Type},
        {"statut_bdiff", type text}, {"nb_feux", Int64.Type}, {"fwi_moyen", type number}
    }, "en-US"),
    Renommer = Table.RenameColumns(Types, {
        {"date", "Date"}, {"departement", "Code département"}, {"niveau", "Niveau"},
        {"statut_bdiff", "Statut BDIFF"}, {"nb_feux", "Nb feux"}, {"fwi_moyen", "FWI moyen"}
    })
in
    Table.Buffer(Renommer)
