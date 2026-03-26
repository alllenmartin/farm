from .models import Region
def get_region_by_ussd(option):
    region_map = {
        "1": "Oriamatera",
        "2": "Oware",
        "3": "Abuogo"
    }

    name = region_map.get(option)
    if not name:
        return None

    return Region.query.filter_by(name=name).first()