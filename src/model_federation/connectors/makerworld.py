from __future__ import annotations

from model_federation.connectors.base import BaseConnector
from model_federation.schemas import (
    ConnectorStatus,
    ModelDetails,
    ModelSummary,
    Platform,
    PlatformInfo,
)


class MakerWorldConnector(BaseConnector):
    platform = Platform.MAKERWORLD

    def info(self) -> PlatformInfo:
        return PlatformInfo(
            platform=self.platform,
            status=ConnectorStatus.PLANNED,
            auth_required=False,
            supports_search=False,
            supports_details=False,
            notes=(
                "Planned as a web extraction connector. We still need stable selectors, "
                "pagination handling, and public comment extraction."
            ),
        )

    async def search(self, query: str, limit: int = 10) -> list[ModelSummary]:
        raise NotImplementedError(self.info().notes)

    async def get_details(self, model_ref: str) -> ModelDetails:
        raise NotImplementedError(self.info().notes)
