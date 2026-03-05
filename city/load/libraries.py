from pathlib import Path
from django.contrib.gis.utils import LayerMapping
import city 


library_mapping = {
    'name': 'name',
    'streetname': 'streetname',
    'housenum': 'housenum',
    'city': 'city',
    'zip': 'zip',
    'url': 'url',
    'bin': 'bin',
    'bbl': 'bbl',
    'x': 'x',
    'y': 'y',
    'system': 'system',
    'borocode': 'borocode',
    'geom': 'MULTIPOINT',
}

library_shp = Path(city.__file__).resolve().parent/"data/Libraries"/"geo_export_f9a9af5c-cadd-45c0-a7a8-fc3ad202a038.shp"

def run(verbose=True):
    lm = LayerMapping(city.models.Library, library_shp, library_mapping, transform=False)
    lm.save(strict=True, verbose=verbose)
