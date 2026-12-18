from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
CONTROLLED_VOCABULARIES_PATH = (
    Path(__file__).resolve().parents[1] / "resources" / "controlled_vocabularies.json"
)

DATE_FIELD_HINTS = {
    "date",
    "datetime",
    "fecha",
    "time",
    "timestamp",
    "created",
    "updated",
    "modified",
    "issued",
}

LATITUDE_FIELD_HINTS = {"lat", "latitude", "y", "latitud"}
LONGITUDE_FIELD_HINTS = {"lon", "lng", "long", "longitude", "x", "longitud"}
LANGUAGE_FIELD_HINTS = {"lang", "language", "idioma", "locale"}

