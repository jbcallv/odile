from typing import Literal

from pydantic import BaseModel, Field

FindingKey = Literal["undertone", "skin_tone", "face_shape", "eyes", "lips", "features"]
Occasion = Literal["natural", "night_out", "baddie", "everyday", "evening", "editorial"]
Tier = Literal["designed", "consultation"]


class QuizAnswers(BaseModel):
    skin_type: str
    routine: str
    look: str
    budget: str


class AnalysisRequest(BaseModel):
    photo_paths: list[str] = Field(min_length=1, max_length=3)
    quiz: QuizAnswers


class Finding(BaseModel):
    key: FindingKey
    label: str
    value: str
    note: str


class LookColors(BaseModel):
    lips: str
    cheeks: str
    eyes: str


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
    report: Report


class CheckoutRequest(BaseModel):
    tier: Tier
    analysis_id: str | None = None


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
    regions: dict[Region, RegionGeometry] = {}
    retry: bool = False


class RegionRender(BaseModel):
    region: Region
    url: str
    box: list[float]


RenderStatus = Literal["done", "pending", "failed"]


class RenderResponse(BaseModel):
    occasion: Occasion
    status: RenderStatus
    full_url: str | None
    portrait_url: str | None
    regions: list[RegionRender]


class LookAccess(BaseModel):
    portrait_url: str | None
    paid: bool
    free_looks: int
    unlocked: list[str]
    renders: dict[str, str]
