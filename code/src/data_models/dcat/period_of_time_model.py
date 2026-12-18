# external imports
from typing import Any
from dataclasses import dataclass
# internal imports
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.utilities.utils import (
    jsonld_value
)


@dataclass
class PeriodOfTime:
    """
    Represents a time interval with an optional start and end date. Used to define
    the temporal coverage of a dataset or catalog.
    """

    start_date: LiteralValue | None = None
    end_date: LiteralValue | None = None
    beginning: LinkedResource | None = None
    end: LinkedResource | None = None

    # Converts the time interval to JSON-LD format using dct:PeriodOfTime type
    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@type": "dct:PeriodOfTime",
            "dcat:startDate": self.start_date.to_jsonld() if self.start_date else None,
            "dcat:endDate": self.end_date.to_jsonld() if self.end_date else None,
            "time:hasBeginning": jsonld_value(self.beginning),
            "time:hasEnd": jsonld_value(self.end),
        }
