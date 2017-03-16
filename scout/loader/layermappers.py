import os
from django.contrib.gis.utils import LayerMapping 
from scout.models import Museum, CityPark

# Auto-generated `LayerMapping` dictionary for Museum model
museum_mapping = {
    'city' : 'city',
    'name' : 'name',
    'address2' : 'address2',
    'tel' : 'tel',
    'zip' : 'zip',
    'adress1' : 'adress1',
    'url' : 'url',
    'geom' : 'MULTIPOINT',
}

museum_shp = os.path.abspath(
    os.path.join(os.path.dirname(__file__),
    'data/Museums','geo_export_5427498f-0cc0-4702-a3bc-b75826c0f54e.shp'),
)

def load_museums(verbose=True):
    lm = LayerMapping(
        Museum, museum_shp, museum_mapping,
        transform=False, encoding='iso-8859-1',
    )
    lm.save(strict=True, verbose=verbose)

# scout.CityPark LayerMapping
park_mapping = {
    'location' : 'location',
    'communityb' : 'communityb',
    'nys_senate' : 'nys_senate',
    'signname' : 'signname',
    'zipcode' : 'zipcode',
    'us_congres' : 'us_congres',
    'gispropnum' : 'gispropnum',
    'borough_str' : 'borough',
    'waterfront' : 'waterfront',
    'nys_assemb' : 'nys_assemb',
    'councildis' : 'councildis',
    'acres' : 'acres',
    'typecatego' : 'typecatego',
    'address' : 'address',
    'geom' : 'MULTIPOLYGON',
}

park_shp = os.path.abspath(
    os.path.join(os.path.dirname(__file__), 'data/Parks',
    'geo_export_290815dd-969a-4b86-a628-8d22d38eadb4.shp'),
)

def load_parks(verbose=True):
    lm = LayerMapping(
        CityPark, park_shp, park_mapping,
        transform=False, encoding='iso-8859-1',
    )
    lm.save(strict=True,verbose=verbose)


