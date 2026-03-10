from __future__ import annotations

from model_federation.connectors.base import BaseConnector
from model_federation.schemas import (
    ConnectorStatus,
    ModelDetails,
    ModelSummary,
    Platform,
    PlatformInfo,
)


class PrintablesConnector(BaseConnector):
    platform = Platform.PRINTABLES

    def info(self) -> PlatformInfo:
        return PlatformInfo(
            platform=self.platform,
            status=ConnectorStatus.PLANNED,
            auth_required=False,
            supports_search=False,
            supports_details=False,
            notes=(
                "Planned as a web extraction connector. We need a stable public search path, "
                "normalized model IDs, and comment/make harvesting."
            ),
        )

    async def search(self, query: str, limit: int = 10) -> list[ModelSummary]:
        raise NotImplementedError(self.info().notes)

    async def get_details(self, model_ref: str) -> ModelDetails:
        raise NotImplementedError(self.info().notes)
