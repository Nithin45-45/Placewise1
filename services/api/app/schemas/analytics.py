from pydantic import BaseModel


class MetricCard(BaseModel):
    label: str
    value: str
    delta: str


class AnalyticsResponse(BaseModel):
    kpis: list[MetricCard]
    pipeline: dict[str, int]
    branch_distribution: dict[str, int]
