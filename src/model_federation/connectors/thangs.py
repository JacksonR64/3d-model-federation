from __future__ import annotations

from model_federation.connectors.base import BaseConnector
from model_federation.schemas import (
    ConnectorStatus,
    ModelDetails,
    ModelSummary,
    Platform,
    PlatformInfo,
)


class ThangsConnector(BaseConnector):
    platform = Platform.THANGS

    def info(self) -> PlatformInfo:
        return PlatformInfo(
            platform=self.platform,
            status=ConnectorStatus.PLANNED,
            auth_required=False,
            supports_search=False,
            supports_details=False,
            notes=(
                "Planned as an aggregator-oriented connector. It is useful for discovery, "
                "but still needs direct metadata extraction before it can serve as a clean "
                "normalized source."
            ),
        )

    async def search(self, query: str, limit: int = 10) -> list[ModelSummary]:
        raise NotImplementedError(self.info().notes)

    async def get_details(self, model_ref: str) -> ModelDetails:
        raise NotImplementedError(self.info().notes)
