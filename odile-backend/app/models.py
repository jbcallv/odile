from typing import Literal

from pydantic import BaseModel, Field, field_validator

FindingKey = Literal["undertone", "skin_tone", "face_shape", "eyes", "lips", "features"]
Occasion = Literal["soft_glam", "night_out", "full_glam"]
LEGACY_OCCASIONS = {"natural": "soft_glam", "everyday": "soft_glam", "evening": "night_out", "baddie": "full_glam", "editorial": "full_glam"}


def current_occasion(value: str) -> str:
    return LEGACY_OCCASIONS.get(value, value)
Tier = Literal["look", "designed", "consultation"]
FULL_TIERS = ("designed", "consultation")


class QuizAnswers(BaseModel):
    notice: str = ""
    soften: list[str] = []
    vibe: str = ""
    lip: str = ""
    never: list[str] = []
    skin_type: str = ""
    budget: str = ""


class AnalysisRequest(BaseModel):
    photo_paths: list[str] = Field(min_length=1, max_length=3)
    quiz: QuizAnswers


class Finding(BaseModel):
    key: FindingKey
    label: str
    value: str
    note: str


class LookColors(BaseModel):
    lips: str = "#B5736A"
    cheeks: str = "#D9887A"
    eyes: str = "#B48477"


class Product(BaseModel):
    id: str
    brand: str
    name: str
    category: Literal["lips", "cheeks", "eyes"]
    shade: str
    hex: str
    price_cents: int | None = None
    url: str | None = None
    image_url: str | None = None


class Look(BaseModel):
    occasion: Occasion

    @field_validator("occasion", mode="before")
    @classmethod
    def rename_occasion(cls, value: str) -> str:
        return current_occasion(value)

    name: str
    description: str
    steps: list[str]
    colors: LookColors
    products: list[Product]


class Report(BaseModel):
    summary: str
    findings: list[Finding]
    looks: list[Look]


class AnalysisResponse(BaseModel):
    id: str
    created_at: str
    photo_paths: list[str]
    quiz: QuizAnswers = QuizAnswers()
    report: Report


class CheckoutRequest(BaseModel):
    tier: Tier
    analysis_id: str | None = None
    occasion: Occasion | None = None

    @field_validator("occasion", mode="before")
    @classmethod
    def rename_occasion(cls, value: str | None) -> str | None:
        return current_occasion(value) if value else value


class CheckoutResponse(BaseModel):
    url: str


class OrderResponse(BaseModel):
    id: str
    tier: Tier
    status: str
    created_at: str


Region = Literal["lips", "eyes", "cheeks"]


class RegionGeometry(BaseModel):
    box: list[float] = Field(min_length=4, max_length=4)
    masks: list[list[list[float]]]
    holes: list[list[list[float]]] = []


class RenderRequest(BaseModel):
    analysis_id: str
    occasion: Occasion

    @field_validator("occasion", mode="before")
    @classmethod
    def rename_occasion(cls, value: str) -> str:
        return current_occasion(value)

    regions: dict[Region, RegionGeometry] = {}
    retry: bool = False


class RegionRender(BaseModel):
    region: Region
    url: str
    box: list[float]


RenderStatus = Literal["done", "pending", "failed", "busy"]


class RenderResponse(BaseModel):
    occasion: Occasion
    status: RenderStatus
    full_url: str | None
    display_url: str | None = None
    portrait_url: str | None
    regions: list[RegionRender]
    products: list[Product] = []


class LookAccess(BaseModel):
    portrait_url: str | None
    paid: bool
    free_looks: int
    unlocked: list[str]
    purchased: list[str] = []
    look_price_cents: int = 499
    renders: dict[str, str]
