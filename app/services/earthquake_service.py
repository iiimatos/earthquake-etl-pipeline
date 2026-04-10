from app.models import Earthquake
from datetime import datetime


def transform_data(raw_data):
    earthquakes = []

    for feature in raw_data['features']:
        props = feature['properties']
        coords = feature['geometry']['coordinates']

        earthquakes.append({
            'id': feature['id'],
            'magnitude': props['mag'],
            'place': props['place'],
            'time': datetime.fromtimestamp(props['time'] / 1000),
            'longitude': coords[0],
            'latitude': coords[1]
        })

    return earthquakes

def save_earthquakes(session, data):
    for eq in data:
        exists = session.get(Earthquake, eq['id'])

        if not exists:
            earthquake = Earthquake(**eq)
            session.add(earthquake)

    session.commit()