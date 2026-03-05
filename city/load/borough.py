from pathlib import Path
import city 
from django.contrib.gis.utils import LayerMapping 
from city.models import Borough 


borough_mapping = {
    'borocode': 'borocode',
    'boroname': 'boroname',
    'shape_area': 'shape_area',
    'shape_leng': 'shape_leng',
    'geom': 'MULTIPOLYGON',
}

borough_shp = Path(city.__file__).resolve().parent/"data"/"Borough Boundaries_20260304/geo_export_03b3d627-6556-41e4-98ef-182078c71ecc.shp"

def run(verbose=True):
    lm = LayerMapping(Borough, borough_shp, borough_mapping, transform=False)
    lm.save(strict=True, verbose=verbose)

