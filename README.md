# Disputa de la laguna del Desierto entre Argentina y Chile

Líneas reclamadas por Chile y por Argentina entre el hito 62 y el monte Fitz Roy, el límite de los mapas del laudo de 1902 y del demarcador de 1903, la porción que el tribunal arbitral de 1994 dejó a Chile y la zona en disputa.

Todo en WGS 84 (EPSG:4326), coordenadas en orden longitud, latitud. Cada entidad está en GeoJSON y en shapefile, sola y dentro de la colección de su categoría; `kml/` trae el KML completo, con sus carpetas y estilos.

![Mapa de comprobación](comprobaciones/mapa.png)

## Trazados (líneas reclamadas por cada parte)

Colección: `geojson/lagunadeldesierto_trazados.geojson` y `shp/lagunadeldesierto_trazados.*`.

| Archivo (`geojson/trazados/` y `shp/trazados/`) | Entidad | Grupo | Medida |
| --- | --- | --- | --- |
| `limite_reclamado_por_chile` | Límite reclamado por Chile | Disputa de la laguna del Desierto entre Argentina y Chile | 44 km |
| `limite_reclamado_por_argentina` | Límite reclamado por Argentina | Disputa de la laguna del Desierto entre Argentina y Chile | 71 km |
| `pequena_porcion_reclamada_en_algunos_mapas_por_chile_final_del_cordon_` | Pequeña porción reclamada en algunos mapas por Chile (final del cordón Martínez de Rozas) | Disputa de la laguna del Desierto entre Argentina y Chile | 12 km |

## Límites (laudo, revisiones y frontera acordada)

Colección: `geojson/lagunadeldesierto_limites.geojson` y `shp/lagunadeldesierto_limites.*`.

| Archivo (`geojson/limites/` y `shp/limites/`) | Entidad | Grupo | Medida |
| --- | --- | --- | --- |
| `limite_en_el_mapa_del_laudo_de_1902` | Límite en el mapa del laudo de 1902 | Disputa de la laguna del Desierto entre Argentina y Chile | 45 km |
| `limite_en_el_mapa_del_demarcador_de_1903` | Límite en el mapa del demarcador de 1903 | Disputa de la laguna del Desierto entre Argentina y Chile | 49 km |
| `pequena_porcion_del_limite_cedida_a_chile_por_el_tribunal_arbitral_de_` | Pequeña porción del límite cedida a Chile por el tribunal arbitral de 1994 | Disputa de la laguna del Desierto entre Argentina y Chile | 4 km |

## Zonas (áreas entre las líneas)

Colección: `geojson/lagunadeldesierto_zonas.geojson` y `shp/lagunadeldesierto_zonas.*`.

| Archivo (`geojson/zonas/` y `shp/zonas/`) | Entidad | Grupo | Medida |
| --- | --- | --- | --- |
| `zona_en_disputa` | Zona en disputa | Área entre la línea reclamada por Chile y la reclamada por Argentina, del hito 62 al monte Fitz Roy. | 482 km² |

Las medidas son geodésicas sobre el elipsoide WGS 84 y se calculan de las geometrías de este repositorio; miden estos contornos, no son cifras oficiales.

## Fuentes y método

- Las líneas vienen sin cambios del KML del autor «Disputa de la laguna del Desierto entre Argentina y Chile».
- La zona en disputa es el polígono que cierran la línea chilena y la argentina, que parten y terminan en los mismos puntos (a menos de 100 m). El laudo de 1994 dio la razón a Argentina casi en toda la zona.

Las geometrías son una reconstrucción cartográfica y no tienen valor oficial.

## Regenerar

`scripts/armar_kml_nuevos.py` arma el KML de trabajo y `scripts/armar_repo_conflicto.py` lee el KML y escribe todo lo demás, comprobando que cada shapefile se lea de vuelta igual. Sus rutas apuntan a la carpeta de trabajo original.

## Licencia

Apache 2.0.
