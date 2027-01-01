# -*- coding: utf-8 -*-
"""Arma los KML de trabajo de los conflictos que no tienen un KML propio del autor, juntando entidades de sus otros KML
y de la base Natural Earth corregida. Después se corre armar_repo_conflicto.py con el mismo nombre de caso.
Uso: python armar_kml_nuevos.py laguna|tratado1984|patagonia|peru"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
from pyproj import Geod
from shapely.geometry import LineString, Polygon, shape
from shapely.ops import linemerge, unary_union

AQUI = os.path.dirname(os.path.abspath(__file__)); U = r'D:\Mapas KML'
NS = {'k': 'http://www.opengis.net/kml/2.2'}; GEOD = Geod(ellps='WGS84')

def toma(kml, patron):
    """Geometrías del único placemark del KML del autor cuyo nombre calza con el patrón."""
    pms = [pm for pm in ET.parse(os.path.join(U, kml)).getroot().iter('{%s}Placemark' % NS['k'])
           if re.search(patron, pm.findtext('k:name', '', NS)) and pm.find('.//k:Point', NS) is None]
    assert len(pms) == 1, (kml, patron, len(pms))
    def cs(e): return [tuple(float(v) for v in c.split(',')[:2]) for c in e.text.split()]
    gs = [LineString(cs(e)) for e in pms[0].iterfind('.//k:LineString/k:coordinates', NS)]
    gs += [Polygon(cs(p.find('k:outerBoundaryIs//k:coordinates', NS))) for p in pms[0].iterfind('.//k:Polygon', NS)]
    assert gs, patron
    return gs

def escribe(caso, titulo, ents):
    """ents: (nombre, descripción, geometría shapely, color KML aabbggrr)."""
    def c(ring): return ' '.join('%.8f,%.8f,0' % (x, y) for x, y in ring)
    L = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>%s</name>' % escape(titulo)]
    for n, d, g, col in ents:
        assert not g.is_empty and g.is_valid, n
        geo = ''
        for q in getattr(g, 'geoms', [g]):
            assert q.geom_type in ('LineString', 'Polygon'), (n, q.geom_type)
            if q.geom_type == 'Polygon':
                geo += '<Polygon><outerBoundaryIs><LinearRing><coordinates>%s</coordinates></LinearRing></outerBoundaryIs>%s</Polygon>' % (
                    c(q.exterior.coords), ''.join('<innerBoundaryIs><LinearRing><coordinates>%s</coordinates></LinearRing></innerBoundaryIs>' % c(i.coords) for i in q.interiors))
            else: geo += '<LineString><tessellate>1</tessellate><coordinates>%s</coordinates></LineString>' % c(q.coords)
        L.append('<Placemark><name>%s</name><description>%s</description><Style><LineStyle><color>%s</color><width>3</width></LineStyle>'
                 '<PolyStyle><color>66%s</color></PolyStyle></Style><MultiGeometry>%s</MultiGeometry></Placemark>' % (escape(n), escape(d), col, col[2:], geo))
    L.append('</Document></kml>')
    os.makedirs(os.path.join(AQUI, caso), exist_ok=True); ruta = os.path.join(AQUI, caso, caso + '.kml')
    open(ruta, 'w', encoding='utf8').write('\n'.join(L)); ET.parse(ruta)   # lo escrito es XML bien formado
    for n, _, g, _ in ents: print('%-75s %s' % (n[:75], g.geom_type))

def laguna():
    k = 'Disputa de la laguna del Desierto entre Argentina y Chile.kml'
    ch, ar = toma(k, r'^Límite reclamado por Chile$')[0], toma(k, r'^Límite reclamado por Argentina$')[0]
    d = [GEOD.inv(*p, *q)[2] for p, q in ((ch.coords[-1], ar.coords[0]), (ar.coords[-1], ch.coords[0]))]
    assert max(d) < 100, d   # las dos líneas parten y terminan en los mismos puntos (hito 62 y Fitz Roy): entre ambas queda la zona
    zona = Polygon(list(ch.coords) + list(ar.coords)); assert zona.is_valid
    ents = [(n, '', toma(k, p)[0], col) for n, p, col in [
        ('Límite reclamado por Chile', r'^Límite reclamado por Chile$', 'ff0000ff'), ('Límite reclamado por Argentina', r'^Límite reclamado por Argentina$', 'ffffaa00'),
        ('Límite en el mapa del laudo de 1902', r'mapa del laudo de 1902', 'ff00aa00'), ('Límite en el mapa del demarcador de 1903', r'demarcador de 1903', 'ff00ffff'),
        ('Pequeña porción del límite cedida a Chile por el tribunal arbitral de 1994', r'cedida a Chile', 'ffff00ff'),
        ('Pequeña porción reclamada en algunos mapas por Chile (final del cordón Martínez de Rozas)', r'Martínez de Rozas', 'ff0080ff')]]
    ents.append(('Zona en disputa', 'Área entre la línea reclamada por Chile y la reclamada por Argentina, del hito 62 al monte Fitz Roy.', zona, 'ff00ffff'))
    escribe('laguna', 'Disputa de la laguna del Desierto entre Argentina y Chile', ents)

def tratado1984():
    p = 'Disputa por la plataforma continental extendida en el Mar de la Zona Austral entre Argentina y Chile.kml'
    escribe('tratado1984', 'Tratado de Paz y Amistad de 1984 entre Argentina y Chile', [
        ('Límite de 1984 en el canal Beagle', 'Línea del laudo de 1977 en el canal Beagle, que el tratado mantuvo (artículo 7).',
         toma('Conflicto del Beagle entre Argentina y Chile.kml', r'Límite de 1977 en el canal Beagle')[0], 'ff00aa00'),
        ('Límite de 1984 en el mar de la Zona Austral', 'Puntos A a F del artículo 7, desde el término del canal Beagle hasta el sur del cabo de Hornos.',
         toma(p, r'Límite de 1984 en el mar abierto')[0], 'ff0000ff'),
        ('Límite de 1984 en la boca oriental del estrecho de Magallanes', 'Recta entre punta Dungeness y cabo del Espíritu Santo (artículo 10).',
         LineString(list(dict.fromkeys(toma(p, r'Límite oriental del Estrecho')[0].coords))), 'ffffaa00')])

def patagonia():
    B = json.load(open(os.path.join(AQUI, 'natural_earth_fix', 'out', 'chl_arg_10m_poligonos.geojson'), encoding='utf8'))['features']
    base = {f['properties']['SOVEREIGNT']: shape(f['geometry']).buffer(0) for f in B}
    F = json.load(open(os.path.join(AQUI, 'natural_earth_fix', 'out', 'chl_arg_10m_frontera.geojson'), encoding='utf8'))['features']
    moderno = toma('Virreinato del Perú.kml', r'Tierras Magallánicas')[0].buffer(0)
    oriental = moderno.intersection(base['Argentina'])
    oriental = unary_union([q for q in getattr(oriental, 'geoms', [oriental]) if q.geom_type == 'Polygon' and q.area > 1e-4])   # sin las astillas del borde
    frontera = unary_union([shape(f['geometry']) for f in F]).intersection(moderno.buffer(0.3))
    frontera = linemerge(frontera) if frontera.geom_type == 'MultiLineString' else frontera
    frontera = unary_union([q for q in getattr(frontera, 'geoms', [frontera]) if q.geom_type == 'LineString'])
    c1775 = 'Capitanía General de Chile, 1775.kml'
    escribe('patagonia', 'Patagonia Oriental: reclamación chilena anterior a 1881', [
        ('Tierras Magallánicas o Chile Moderno (1775)', 'Territorio rotulado «Chile Moderno» en el mapa de Cano y Olmedilla de 1775, base cartográfica de la reclamación chilena.', moderno, 'ff0000ff'),
        ('Patagonia Oriental (parte del Chile Moderno que quedó para Argentina)', 'Parte del Chile Moderno de 1775 que hoy es territorio argentino, según la base Natural Earth 1:10.000.000 corregida.', oriental, 'ffffaa00'),
        ('Límite de 1775 hacia el Atlántico', 'Límite norte del Chile Moderno entre el río Quinto y el Atlántico, según el mapa de 1775.', toma(c1775, r'^Límite hacia el Atlántico')[0], 'ff00ffff'),
        ('Límite de 1775 en el río Quinto', 'Tramo del límite de 1775 que sigue el río Quinto.', toma(c1775, r'^Río Quinto')[0], 'ff00ffff'),
        ('Límite de 1881 (frontera vigente)', 'Frontera entre Chile y Argentina acordada en el tratado de 1881 y sus laudos posteriores, de la base Natural Earth 1:10.000.000 corregida.', frontera, 'ff00aa00'),
        ('Límite de 1881 en Tierra del Fuego', 'Meridiano fijado por el tratado de 1881 en la isla Grande de Tierra del Fuego.',
         toma('Protocolo de 1893 de Argentina y Chile en Tierra del Fuego.kml', r'Límite establecido en 1881')[0], 'ff00aa00')])

if __name__ == '__main__':
    {'laguna': laguna, 'tratado1984': tratado1984, 'patagonia': patagonia}[sys.argv[1]]()
