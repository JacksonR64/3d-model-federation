from __future__ import annotations

from model_federation.connectors import (
    MakerWorldConnector,
    PrintablesConnector,
    ThangsConnector,
    ThingiverseConnector,
)
from model_federation.connectors.base import BaseConnector
from model_federation.schemas import Platform


def build_connectors() -> dict[Platform, BaseConnector]:
    connectors: dict[Platform, BaseConnector] = {}
    for connector in (
        ThingiverseConnector(),
        MakerWorldConnector(),
        PrintablesConnector(),
        ThangsConnector(),
    ):
        connectors[connector.platform] = connector
    return connectors
