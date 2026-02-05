import geocoder

def geocode(address):
    """
    Geocode a given 'address' value and return the corresponding coords
    """
    coordinates = None 
    try:
        print(coordinates) 
        # do stuff here
    except (Exception, e):
        print(e) 
    return coordinates 

def reverse_geocode(coords):
    location = None 
    try:
        print("")
        #reverse geocde here 
    except (Exception, e):
        print(e)
    return location 


def build_point(lon, lat):
    """
    Build and return a GEOS Point object from the lon and lat values supplied.
    """
    from django.contrib.gis.geos import Point 
    try:
        point = Point(lon, lat)
        return point
    except (Exception, e):
        return None
