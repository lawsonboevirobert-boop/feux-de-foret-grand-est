// Table de faits (chargée) : tous les jours x départements des années où la BDIFF est renseignée (2006-2025),
// avec le FWI du département et le nombre de feux du jour. Chaque jour reçoit un des 4 niveaux de danger
// d'après son FWI : faible sous 11,2, modéré de 11,2 à 23,0, élevé de 23,0 à 38, très élevé à partir de 38
// (seuils décidés le 09/12, #147). Le bulletin Météo des forêts ne suffit pas : il ne couvre que juin à
// septembre depuis 2024, et n'a jamais été « très élevé » dans le Grand Est en 2024-2025.
// Règle P1 : une année non renseignée n'entre pas ; dans une année renseignée, un jour sans feu compte 0.
let
    Renseignes = Table.SelectRows(JoursDepartement, each [Statut BDIFF] = "renseigné" and [FWI moyen] <> null),
    Feux = Table.ReplaceValue(Renseignes, null, 0, Replacer.ReplaceValue, {"Nb feux"}),
    AjoutNiveau = Table.AddColumn(Feux, "Niveau FWI", each
        if [FWI moyen] < 11.2 then 1 else if [FWI moyen] < 23 then 2 else if [FWI moyen] < 38 then 3 else 4, Int64.Type),
    Final = Table.SelectColumns(AjoutNiveau, {"Date", "Code département", "FWI moyen", "Niveau FWI", "Nb feux"})
in
    Final
