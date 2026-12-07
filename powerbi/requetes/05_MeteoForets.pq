// Table de faits (chargée) : les jours x départements où la Météo des forêts est publiée
// (juin à septembre, depuis 2024), tirés de fait_jour_departement, avec le nombre de feux du jour.
// Règle P1 : si la BDIFF n'a aucun feu pour ce département et cette année, l'année est « non renseigné » ;
// 2026 est « non publié », la BDIFF ne la couvre pas encore. Dans les deux cas le nombre de feux
// reste vide, jamais 0.
let
    Publies = Table.SelectRows(JoursDepartement, each [Niveau] <> null),
    AjoutStatut = Table.AddColumn(Publies, "BDIFF renseignée", each [Statut BDIFF] = "renseigné", type logical),
    Final = Table.SelectColumns(AjoutStatut, {"Date", "Code département", "Niveau", "BDIFF renseignée", "Nb feux"})
in
    Final
