// Table de paramètre (chargée, reliée à rien) : le seuil de FWI du Grand Est au-dessus duquel on lance
// le dispositif renforcé, de mars à octobre. Elle sert au segment de la page FWI.
// Les valeurs exactes sortent du pipeline : python -m src.h3 caler (#99) et python -m src.q4 (#103).
#table(
    type table [Ordre = Int64.Type, #"Seuil FWI" = number, #"Seuil de FWI" = text],
    {
        // 14,1 : seuil fixe calé sur 2006-2016 (Q4) ; 20,4 : seuil de la saison 2025, recalé sur 2014-2024 (Q4) ;
        // 23,0 : valeur de départ du KPI, calé sur 2017-2022 (H3)
        {1, 14.067525344918087, "14,1 (fixe, 2006-2016)"},
        {2, 20.352152051365902, "20,4 (recalé, saison 2025)"},
        {3, 23.039392380902445, "23,0 (valeur de départ)"}
    }
)
