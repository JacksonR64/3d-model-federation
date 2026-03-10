from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field, HttpUrl


class Platform(str, Enum):
    THINGIVERSE = "thingiverse"
    MAKERWORLD = "makerworld"
    PRINTABLES = "printables"
    THANGS = "thangs"


class ConnectorStatus(str, Enum):
    READY = "ready"
    PLANNED = "planned"
    BLOCKED = "blocked"


class Comment(BaseModel):
    author: str | None = None
    body: str | None = None
    created_at: str | None = None
    like_count: int | None = None
    url: HttpUrl | None = None


class ModelSummary(BaseModel):
    platform: Platform
    model_id: str
    title: str
    creator: str | None = None
    url: HttpUrl
    summary: str | None = None
    tags: list[str] = Field(default_factory=list)
    license: str | None = None
    like_count: int | None = None
    download_count: int | None = None
    make_count: int | None = None
    comment_count: int | None = None


class ModelDetails(ModelSummary):
    description: str | None = None
    image_urls: list[HttpUrl] = Field(default_factory=list)
    file_urls: list[HttpUrl] = Field(default_factory=list)
    comments: list[Comment] = Field(default_factory=list)
    raw_source: dict = Field(default_factory=dict)


class SearchResponse(BaseModel):
    query: str
    platforms: list[Platform]
    results: list[ModelSummary]
    warnings: list[str] = Field(default_factory=list)


class PlatformInfo(BaseModel):
    platform: Platform
    status: ConnectorStatus
    auth_required: bool = False
    supports_search: bool = False
    supports_details: bool = False
    notes: str | None = None
