"""Agent-facing source routing. This directory never impersonates a live query."""
from copy import deepcopy

FOOTBALL_METRIC_GROUPS = {
    'participation': ('matches_played', 'starts', 'substitute_appearances', 'minutes_played'),
    'attack': ('goals', 'assists', 'shots', 'shots_on_target', 'shots_off_target', 'shots_blocked',
               'penalties_taken', 'penalty_goals', 'penalties_missed', 'offsides', 'big_chances_missed', 'expected_goals'),
    'creation_and_passing': ('chances_created', 'big_chances_created', 'key_passes', 'expected_assists',
                             'passes_attempted', 'passes_completed', 'pass_accuracy', 'crosses_attempted',
                             'crosses_completed', 'long_balls_attempted', 'long_balls_completed',
                             'touches', 'dribbles_attempted', 'dribbles_completed'),
    'defence_and_duels': ('duels_contested', 'duels_won', 'aerial_duels_contested', 'aerial_duels_won',
                          'tackles_attempted', 'tackles_won', 'interceptions', 'recoveries',
                          'clearances', 'blocks', 'own_goals'),
    'goalkeeping': ('clean_sheets', 'goals_conceded', 'saves', 'save_percentage', 'penalties_saved'),
    'discipline': ('fouls_committed', 'fouls_suffered', 'yellow_cards', 'second_yellow_cards', 'red_cards'),
    'physical': ('distance_covered', 'sprints', 'top_speed'),
}
FOOTBALL_STANDARD_METRICS = tuple(metric for group in FOOTBALL_METRIC_GROUPS.values() for metric in group)
FOOTBALL_METRIC_LABELS_ES = {
    'matches_played': 'Partidos jugados', 'starts': 'Titularidades',
    'substitute_appearances': 'Entradas como suplente', 'minutes_played': 'Minutos jugados',
    'goals': 'Goles', 'assists': 'Asistencias', 'shots': 'Tiros',
    'shots_on_target': 'Tiros a puerta', 'shots_off_target': 'Tiros fuera',
    'shots_blocked': 'Tiros bloqueados', 'penalties_taken': 'Penaltis lanzados',
    'penalty_goals': 'Goles de penalti', 'penalties_missed': 'Penaltis fallados',
    'offsides': 'Fueras de juego', 'big_chances_missed': 'Grandes ocasiones falladas',
    'expected_goals': 'Goles esperados (xG)', 'chances_created': 'Ocasiones creadas',
    'big_chances_created': 'Grandes ocasiones creadas', 'key_passes': 'Pases clave',
    'expected_assists': 'Asistencias esperadas (xA)', 'passes_attempted': 'Pases intentados',
    'passes_completed': 'Pases completados', 'pass_accuracy': 'Precisión de pase',
    'crosses_attempted': 'Centros intentados', 'crosses_completed': 'Centros completados',
    'long_balls_attempted': 'Pases largos intentados',
    'long_balls_completed': 'Pases largos completados', 'touches': 'Toques de balón',
    'dribbles_attempted': 'Regates intentados', 'dribbles_completed': 'Regates completados',
    'duels_contested': 'Duelos disputados', 'duels_won': 'Duelos ganados',
    'aerial_duels_contested': 'Duelos aéreos disputados',
    'aerial_duels_won': 'Duelos aéreos ganados', 'tackles_attempted': 'Entradas intentadas',
    'tackles_won': 'Entradas ganadas', 'interceptions': 'Intercepciones',
    'recoveries': 'Recuperaciones', 'clearances': 'Despejes', 'blocks': 'Bloqueos',
    'own_goals': 'Autogoles', 'clean_sheets': 'Porterías a cero',
    'goals_conceded': 'Goles recibidos', 'saves': 'Paradas',
    'save_percentage': 'Porcentaje de paradas', 'penalties_saved': 'Penaltis detenidos',
    'fouls_committed': 'Faltas cometidas', 'fouls_suffered': 'Faltas recibidas',
    'yellow_cards': 'Tarjetas amarillas', 'second_yellow_cards': 'Segundas amarillas',
    'red_cards': 'Tarjetas rojas', 'distance_covered': 'Distancia recorrida',
    'sprints': 'Sprints', 'top_speed': 'Velocidad máxima',
}


# Entry points are source locations, not promises of API availability or coverage.
_ROWS = [
 ('uefa','football','europe','UEFA','https://wboboxing.com/1__','official_uefa_live'),
 ('euro_2024','football','europe','Eurocopa 2024','https://wboboxing.com/2__','as_competition_player_stats'),
 ('fifa','football','world','FIFA','https://wboboxing.com/3__','official_fifa_live'),
 ('world_cup_2022','football','world','Mundial Qatar 2022','https://wboboxing.com/4__','as_competition_player_stats'),
 ('conmebol','football','americas','CONMEBOL','https://wboboxing.com/5__',''),
 ('copa_america','football','americas','Copa América','https://wboboxing.com/6__','as_competition_player_stats'),
 ('libertadores','football','americas','Copa Libertadores','https://wboboxing.com/7__','classificacao_league_player_stats'),
 ('sudamericana','football','americas','Copa Sudamericana','https://wboboxing.com/8__','classificacao_league_player_stats'),
 ('concacaf','football','americas','CONCACAF','https://wboboxing.com/9__',''),
 ('gold_cup','football','americas','Copa Oro','https://wboboxing.com/10__','as_competition_player_stats'),
 ('afc','football','asia','AFC','https://wboboxing.com/11__',''),
 ('asian_cup','football','asia','Copa Asiática AFC','https://wboboxing.com/12__','official_asian_cup_live'),
 ('caf','football','africa','CAF','https://wboboxing.com/13__',''),
 ('afcon','football','africa','Copa Africana de Naciones','https://wboboxing.com/14__','as_competition_player_stats'),
 ('ofc','football','oceania','OFC','https://wboboxing.com/15__',''),
 ('ofc_nations_cup','football','oceania','Copa de Naciones OFC','https://wboboxing.com/16__','official_ofc_nations_cup_live'),
 ('premier','football','europe','Premier League','https://wboboxing.com/17__','official_premier_live'),
 ('laliga','football','europe','LaLiga','https://wboboxing.com/18__','classificacao_league_player_stats'),
 ('bundesliga','football','europe','Bundesliga','https://wboboxing.com/19__','official_bundesliga_live'),
 ('bundesliga_2','football','europe','2. Bundesliga','https://wboboxing.com/20__','official_bundesliga_live'),
 ('serie_a','football','europe','Serie A','https://wboboxing.com/21__','classificacao_league_player_stats'),
 ('ligue1','football','europe','Ligue 1','https://wboboxing.com/22__','classificacao_league_player_stats'),
 ('portugal','football','europe','Liga Portugal','https://wboboxing.com/23__','classificacao_league_player_stats'),
 ('eredivisie','football','europe','Eredivisie','https://wboboxing.com/24__','eredivisie_player_stats'),
 ('jleague','football','asia','J.League','https://wboboxing.com/25__','official_jleague_live'),
 ('kleague','football','asia','K League','https://wboboxing.com/26__',''),
 ('saudi','football','arab','Saudi Pro League','https://wboboxing.com/27__','as_competition_player_stats'),
 ('uae','football','arab','UAE Pro League','https://wboboxing.com/28__',''),
 ('qatar','football','arab','Qatar Stars League','https://wboboxing.com/29__',''),
 ('mls','football','americas','MLS','https://wboboxing.com/30__','official_mls_live'),
 ('ligamx','football','americas','Liga MX','https://wboboxing.com/31__','ligamx_player_stats'),
 ('brasil','football','americas','CBF','https://wboboxing.com/32__','brasileirao_player_stats'),
 ('argentina','football','americas','Liga Profesional','https://wboboxing.com/33__','classificacao_league_player_stats'),
 ('south_africa','football','africa','PSL','https://wboboxing.com/34__',''),
 ('morocco','football','africa','FRMF','https://wboboxing.com/35__',''),
 ('egypt','football','africa','Egyptian Pro League','https://wboboxing.com/36__',''),
 ('mlb','baseball','americas','MLB','https://wboboxing.com/37__','official_mlb_live'),
 ('npb','baseball','asia','NPB','https://wboboxing.com/38__',''),
 ('kbo','baseball','asia','KBO','https://wboboxing.com/39__',''),
 ('wbsc','baseball','world','WBSC','https://wboboxing.com/40__',''),
 ('wbc','boxing','world','WBC','https://wboboxing.com/41__',''),
 ('wba','boxing','world','WBA','https://wboboxing.com/42__','official_wba_live'),
 ('ibf','boxing','world','IBF','https://wboboxing.com/43__',''),
 ('wbo','boxing','world','WBO','https://wboboxing.com/44__',''),
]

def catalog(sport=None, region=None):
    if sport not in (None,'football','boxing','baseball'): raise ValueError('Deporte no admitido')
    if region not in (None,'world','europe','americas','asia','africa','arab','oceania'): raise ValueError('Región no admitida')
    from lib.football_source_capabilities import configured_fields
    configured = configured_fields() if sport in (None, 'football') else {}
    rows=[]
    for ident,kind,area,label,url,tool in _ROWS:
        if sport and kind!=sport: continue
        if region and area not in (region,'world'): continue
        row=dict(id=ident,sport=kind,region=area,name=label,url=url,
            connector=tool or None,status='source_inspection_only' if ident in ('kleague','uae','qatar','south_africa') or tool=='official_spl_source_status' else 'implemented_requires_live_check' if tool else 'integration_pending',
            coverage_verified=False)
        if kind=='football':
            keys, dynamic = configured.get(tool, (set(), False))
            row['metric_capability'] = {
                'standard_metrics': [metric for metric in FOOTBALL_STANDARD_METRICS if metric in keys],
                'additional_configured_metrics': sorted(keys - set(FOOTBALL_STANDARD_METRICS)),
                'dynamic_metric_discovery': dynamic,
                'scope': 'configured_adapter_fields_not_verified_player_values',
            }
            if ident=='kleague':
                row['integration_note'] = ('Tabla pública disponible; API oficial con authKey obligatorio. '
                                           'El portal restringe copia, almacenamiento y distribución de registros '
                                           'fuera de usos de prensa sin permiso previo. No habilitar exportación del canal.')
            if ident=='uae':
                row['integration_note'] = ('La página ofrece filtros por temporada y competición y comparación de jugadores. '
                                           'Las condiciones permiten reproducción del contenido solo para uso personal no comercial; '
                                           'el sitio advierte que sus estadísticas no deben considerarse oficiales. '
                                           'No habilitar exportación del canal desde esta fuente.')
            if ident=='qatar':
                row['integration_note'] = ('Archivo QSL 2025/26 con veinte goleadores visibles y edición identificada. '
                                           'No acredita cifras del resto de jugadores, métricas adicionales ni '
                                           'separación de play-offs. Falta verificar condiciones de reutilización '
                                           'y un extractor con alcance antes de habilitar exportación.')
            if ident=='south_africa':
                row['integration_note'] = ('La web oficial PSL muestra resultados y noticias, sin catálogo completo '
                                           'de estadísticas individuales verificado. Sus condiciones exigen '
                                           'consentimiento previo por escrito para uso comercial o no privado/educativo. '
                                           'No habilitar cifras del canal desde esta fuente.')
        rows.append(row)
    football_contract = {
        'metrics': list(FOOTBALL_STANDARD_METRICS),
        'missing_value': None,
        'metric_groups': {group: list(metrics) for group, metrics in FOOTBALL_METRIC_GROUPS.items()},
        'source_discovery': {
            'official_bundesliga_live': 'Consulta por nombre 19 rankings públicos de 2024/25 en ambas divisiones alemanas. Tres rankings de diez entradas y 16 vistas de cinco.',
            'official_premier_live': 'Líderes de 20 métricas hasta la jornada 29 de 2024/25. Busca el nombre publicado y añade el club entre paréntesis si hay ambigüedad.',
            'classificacao_league_player_stats': 'Nueve métricas en LaLiga, Premier League, Serie A italiana, Ligue 1 y Primeira Liga 2025/26, y Brasileirão, Primera División argentina, Libertadores y Sudamericana 2025. En Argentina y las copas usa la edición publicada sin atribuir cifras a fases separadas. Busca y reúne jugadores por bloques de tres páginas. Con search_by_name consulta cada nombre publicado por separado.',
            'brasileirao_player_stats': 'Brasileirão Série A 2025. Classificação Geral aporta nueve métricas. Busca por bloques de tres páginas y reúne los resultados. Usa max_blocks para ampliar la búsqueda y next_page como start_page para seguir desde otro bloque.',
            'eredivisie_player_stats': 'Rankings de goles, asistencias, amarillas y rojas de Eredivisie 2025/26 publicados por Voetbal International. Añade el club entre paréntesis si hay varias filas.',
            'ligamx_player_stats': 'Liga MX Apertura 2025 y Clausura 2026. Consulta rankings de AS por lotes de una a seis métricas. Cada cifra conserva su URL y temporada.',
            'as_competition_player_stats': 'AS publica rankings por métrica de Liga Saudí 2025/26 (saudi), Copa Africana 2025 (afcon), Copa Oro 2025 (gold_cup) y Copa América 2024 (copa_america). Se verificaron 25 rankings con filas por edición. En Copa América quedó vacío el ranking de goles en propia puerta. En las otras tres ediciones quedó vacío el de penaltis lanzados. También admite las fases finales de Eurocopa 2024 (euro_2024) y Mundial Qatar 2022 (world_cup_2022). Consulta hasta seis por solicitud. Si hay fallos, shared_metrics indica qué cifras comunes siguen disponibles para una selección explícita en la pieza visual.',
            'official_asian_cup_live': 'Informe oficial de líderes de la Copa Asiática Qatar 2023. Diez rankings de cinco filas; identifica al jugador por nombre publicado y selección.',
            'official_ofc_nations_cup_live': 'Goleadores de la Copa de Naciones OFC masculina 2024. Suma los goles atribuidos por la OFC en sus cinco tablas de fases.',
            'official_mls_live': 'Consulta por nombre las cifras de los goleadores por club de la temporada regular 2025. El catálogo de jugadores completo queda pendiente.',
            'official_uefa_live': 'Usa metrics=standard en consultas por nombre para solicitar las equivalencias comunes. Consulta definitions para detectar estadísticas oficiales adicionales de PLAYER.',
            'official_fifa_live': 'Omite metrics en player_statistics, compare_players o collectible_card para consultar el conjunto publicado.',
            'official_jleague_live': 'Usa metrics=all para consultar todos los rankings integrados; consulta tool_info para ver las métricas admitidas.',
        },
        'instruction': ('Para comparar jugadores usa football_comparison y presenta todas las cifras antes de seleccionar la postal o el video. '
                        'Usa competition para la competición sin eliminatorias y player para el historial por fases. '
                        'Usa el mismo conjunto de métricas para todas las ligas, copas y torneos de fútbol. '
                        'Relaciona los nombres del proveedor con las métricas comunes solo si su definición coincide. '
                        'Conserva toda métrica adicional publicada en el expediente con su clave original y procedencia. '
                        'Aplica cada métrica comparable nueva al mismo catálogo común de todas las competiciones. '
                        'Si falta una cifra o no aplica al jugador, conserva su campo con null. '
                        'Si el usuario pide una métrica concreta, puedes consultar ese subconjunto. '
                        'Si la pieza visual tiene un límite de espacio, muestra el mismo subconjunto para todos '
                        'los jugadores y conserva el expediente completo.'),
    }
    return deepcopy(dict(sources=rows,complete_global_coverage=False,statistics_included=False,
        football_standard=football_contract if sport in (None, 'football') else None,
        instruction='El agente resuelve nombres e IDs, consulta en el momento y conserva fuente, fecha y alcance. Un directorio no es un conector. No pedir al usuario que busque estadísticas. Si no hay acceso comprobado, declarar bloqueo; no inventar ni reutilizar datos antiguos.',
        output_contract={'formats':['player_comparison','collectible_card'],
            'required_scope':['sport','competition','season_or_period','phase','category'],
            'each_fact':['entity_id','metric','value','unit','source_url','retrieved_at','scope'],
            'rules':['Ausente es null, nunca cero.','No sumar club y selección ni mezclar temporadas sin indicación expresa.',
                     'Separar estadísticas de rankings y de estimaciones.','No inferir historial completo a partir de un ranking.',
                     'Las imágenes necesitan procedencia y permiso de uso independientes de las estadísticas.',
                     'Reconsultar antes de una nueva producción; el expediente de una producción es evidencia fechada.']}))
