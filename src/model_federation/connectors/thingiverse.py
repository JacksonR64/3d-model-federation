from __future__ import annotations

import os
from urllib.parse import quote

import httpx

from model_federation.connectors.base import BaseConnector
from model_federation.schemas import (
    ConnectorStatus,
    ModelDetails,
    ModelSummary,
    Platform,
    PlatformInfo,
)


class ThingiverseConnector(BaseConnector):
    platform = Platform.THINGIVERSE
    _base_url = "https://api.thingiverse.com"

    def info(self) -> PlatformInfo:
        return PlatformInfo(
            platform=self.platform,
            status=ConnectorStatus.READY,
            auth_required=True,
            supports_search=True,
            supports_details=True,
            notes=(
                "Uses the documented Thingiverse API. Set THINGIVERSE_TOKEN "
                "to enable live calls."
            ),
        )

    async def search(self, query: str, limit: int = 10) -> list[ModelSummary]:
        payload = await self._request(f"/search/{quote(query)}?type=things&per_page={limit}")
        results: list[ModelSummary] = []
        for item in payload.get("hits", []):
            url = item.get("public_url") or item.get("url")
            if not url:
                continue
            results.append(
                ModelSummary(
                    platform=self.platform,
                    model_id=str(item.get("id")),
                    title=item.get("name") or "Untitled thing",
                    creator=(item.get("creator") or {}).get("name"),
                    url=url,
                    summary=item.get("preview_image"),
                    tags=[tag.get("name") for tag in item.get("tags", []) if tag.get("name")],
                    license=(item.get("license") or {}).get("name"),
                    like_count=item.get("like_count"),
                    download_count=item.get("download_count"),
                    make_count=item.get("collect_count"),
                )
            )
        return results

    async def get_details(self, model_ref: str) -> ModelDetails:
        model_id = self._normalize_model_ref(model_ref)
        payload = await self._request(f"/things/{model_id}")
        image_urls = [
            image.get("sizes", [{}])[-1].get("url")
            for image in payload.get("default_image", [] if isinstance(payload.get("default_image"), dict) else [])
        ]
        if not image_urls and payload.get("preview_image"):
            image_urls = [payload["preview_image"]]

        return ModelDetails(
            platform=self.platform,
            model_id=str(payload.get("id") or model_id),
            title=payload.get("name") or "Untitled thing",
            creator=(payload.get("creator") or {}).get("name"),
            url=payload.get("public_url") or payload.get("url"),
            summary=payload.get("preview_image"),
            description=payload.get("description"),
            tags=[tag.get("name") for tag in payload.get("tags", []) if tag.get("name")],
            license=(payload.get("license") or {}).get("name"),
            like_count=payload.get("like_count"),
            download_count=payload.get("download_count"),
            make_count=payload.get("collect_count"),
            comment_count=payload.get("comment_count"),
            image_urls=[u for u in image_urls if u],
            raw_source=payload,
        )

    def _normalize_model_ref(self, model_ref: str) -> str:
        if model_ref.isdigit():
            return model_ref
        if "/thing:" in model_ref:
            return model_ref.rsplit("thing:", 1)[-1].strip("/")
        return model_ref.rstrip("/").rsplit("/", 1)[-1]

    async def _request(self, path: str) -> dict:
        token = os.getenv("THINGIVERSE_TOKEN")
        if not token:
            raise RuntimeError(
                "Thingiverse connector requires THINGIVERSE_TOKEN. "
                "See README.md before using live search."
            )
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        }
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(f"{self._base_url}{path}", headers=headers)
            response.raise_for_status()
            return response.json()
