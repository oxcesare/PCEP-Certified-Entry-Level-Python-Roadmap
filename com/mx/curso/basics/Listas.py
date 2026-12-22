UNDERSTAT_LIGAS = {
    "EPL": "epl",
    "La Liga": "la_liga",
    "Serie A": "serie_a",
    "Bundesliga": "bundesliga",
    "Ligue 1": "ligue_1",
    "RFPL": "rfpl"
}


def consultar_metricas_partido(liga: str, equipo_local: str, equipo_visitante: str):

    metricas = ""
    if liga in UNDERSTAT_LIGAS:
        # Pipeline 1: Extraer xG, NPxG y xPTS vía Understat
        metricas = "Existen métricas de Understat para la liga seleccionada."
    else:
        # Pipeline 2: Fallback a promedios de goles tradicionales de tu API principal
        metricas = "No existen métricas de Understat para la liga seleccionada. Se utilizarán promedios de goles tradicionales."

    return metricas


def main():
    resultado = consultar_metricas_partido("EPL", "Manchester United", "Liverpool")
    print(resultado)

if __name__ == "__main__":
    main()