from __future__ import annotations

from abc import ABC, abstractmethod

from model_federation.schemas import ModelDetails, ModelSummary, Platform, PlatformInfo


class BaseConnector(ABC):
    platform: Platform

    @abstractmethod
    def info(self) -> PlatformInfo:
        raise NotImplementedError

    @abstractmethod
    async def search(self, query: str, limit: int = 10) -> list[ModelSummary]:
        raise NotImplementedError

    @abstractmethod
    async def get_details(self, model_ref: str) -> ModelDetails:
        raise NotImplementedError
