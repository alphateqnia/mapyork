from pathlib import Path 
import city 
from django.contrib.gis.utils import LayerMapping
from city.models import Park


park_mapping = {
    'gispropnum': 'gispropnum',
    'propertyna': 'propertyna',
    'acres': 'acres',
    'forverwild': 'forverwild',
    'geom': 'MULTIPOLYGON',
}

park_shp = Path(city.__file__).resolve().parent/"data"/"Parks/geo_export_b8f19514-e88b-4f17-b26d-25f31f2d7af3.shp"

def run(verbose=True):
    lm = LayerMapping(Park, park_shp, park_mapping, transform=False)
    lm.save(strict=True, verbose=verbose)