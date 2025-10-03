"""Marketing analytics utilities for phase 4 of the roadmap."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List


@dataclass
class TrendMetrics:
    """Container describing the metrics of a candidate trend."""

    views: int
    engagement_rate: float
    longevity_days: int
    sentiment_score: float = 0.0
    velocity: float = 1.0

    def normalized(self) -> "TrendMetrics":
        """Return a copy of the metrics normalized to safe ranges."""

        return TrendMetrics(
            views=max(self.views, 0),
            engagement_rate=min(max(self.engagement_rate, 0.0), 1.0),
            longevity_days=max(self.longevity_days, 0),
            sentiment_score=min(max(self.sentiment_score, -1.0), 1.0),
            velocity=max(self.velocity, 0.0),
        )


@dataclass
class TrendImpactCalculator:
    """Compute composite scores showing the impact of a trend."""

    view_weight: float = 0.45
    engagement_weight: float = 0.35
    longevity_weight: float = 0.2
    sentiment_weight: float = 0.1
    velocity_weight: float = 0.15

    def calculate(self, metrics: TrendMetrics) -> Dict[str, float]:
        """Calculate an impact score with supporting diagnostic metrics."""

        normalized = metrics.normalized()
        view_component = min(normalized.views / 1_000_000, 1.0)
        engagement_component = normalized.engagement_rate
        longevity_component = min(normalized.longevity_days / 30, 1.0)
        sentiment_component = (normalized.sentiment_score + 1) / 2
        velocity_component = min(normalized.velocity / 2.0, 1.0)

        composite_score = (
            view_component * self.view_weight
            + engagement_component * self.engagement_weight
            + longevity_component * self.longevity_weight
            + sentiment_component * self.sentiment_weight
            + velocity_component * self.velocity_weight
        )

        return {
            "impact_score": round(composite_score, 4),
            "view_component": round(view_component, 4),
            "engagement_component": round(engagement_component, 4),
            "longevity_component": round(longevity_component, 4),
            "sentiment_component": round(sentiment_component, 4),
            "velocity_component": round(velocity_component, 4),
        }


@dataclass
class CompetitorProfile:
    """Summary metrics for a competitor in the same niche."""

    name: str
    share_of_voice: float
    avg_engagement_rate: float
    posting_frequency: int
    top_formats: List[str] = field(default_factory=list)


class CompetitiveAnalyzer:
    """Evaluate how a trend performs relative to competitors."""

    def benchmark_against_competitors(
        self,
        trend_metrics: TrendMetrics,
        competitors: Iterable[CompetitorProfile],
    ) -> Dict[str, Dict[str, float]]:
        """Compare trend metrics against the competitive landscape."""

        normalized = trend_metrics.normalized()
        insights: Dict[str, Dict[str, float]] = {}
        for competitor in competitors:
            engagement_gap = normalized.engagement_rate - competitor.avg_engagement_rate
            share_gap = min(
                max(normalized.views / 1_000_000 - competitor.share_of_voice, -1.0),
                1.0,
            )
            frequency_recommendation = (
                "increase"
                if competitor.posting_frequency > 0
                and normalized.longevity_days / max(competitor.posting_frequency, 1) < 1.0
                else "maintain"
            )
            insights[competitor.name] = {
                "engagement_gap": round(engagement_gap, 4),
                "share_of_voice_gap": round(share_gap, 4),
                "frequency_action": 1.0 if frequency_recommendation == "increase" else 0.0,
            }
        return insights

    def identify_white_space(
        self,
        competitors: Iterable[CompetitorProfile],
    ) -> Dict[str, float]:
        """Highlight under-served content formats across competitors."""

        competitor_list = list(competitors)
        if not competitor_list:
            return {}

        format_counts: Dict[str, int] = {}
        for competitor in competitor_list:
            for fmt in competitor.top_formats:
                format_counts[fmt] = format_counts.get(fmt, 0) + 1

        total_competitors = len(competitor_list)
        opportunity_scores = {
            fmt: round(1 - count / total_competitors, 4)
            for fmt, count in format_counts.items()
        }
        return dict(sorted(opportunity_scores.items(), key=lambda item: item[1], reverse=True))


@dataclass
class ContentOpportunity:
    """Represents a potential content initiative to pursue."""

    format: str
    rationale: str
    expected_lift: float


class ContentOpportunityIdentifier:
    """Identify content opportunities based on trend and competitor data."""

    def generate_opportunities(
        self,
        trend_metrics: TrendMetrics,
        whitespace_scores: Dict[str, float],
        target_formats: Iterable[str] | None = None,
    ) -> List[ContentOpportunity]:
        """Create prioritized content opportunities."""

        normalized = trend_metrics.normalized()
        opportunities: List[ContentOpportunity] = []
        for fmt, score in whitespace_scores.items():
            if target_formats and fmt not in target_formats:
                continue
            rationale = (
                f"{fmt} content under-indexed among competitors; aligns with high engagement"
                if normalized.engagement_rate > 0.5
                else f"{fmt} content shows unmet demand with manageable risk"
            )
            expected_lift = round(score * normalized.engagement_rate * 100, 2)
            opportunities.append(
                ContentOpportunity(format=fmt, rationale=rationale, expected_lift=expected_lift)
            )
        return sorted(opportunities, key=lambda item: item.expected_lift, reverse=True)


class TrendROIModel:
    """Estimate ROI for adopting a new trend."""

    def predict_roi(
        self,
        impact_score: float,
        adoption_cost: float,
        projected_revenue: float,
        risk_factor: float = 0.15,
    ) -> Dict[str, float]:
        """Compute ROI projections based on marketing inputs."""

        if adoption_cost <= 0:
            raise ValueError("adoption_cost must be positive")

        gross_roi = (projected_revenue - adoption_cost) / adoption_cost
        risk_adjusted_roi = gross_roi * max(1 - risk_factor, 0)
        momentum_multiplier = 1 + min(max(impact_score - 0.5, -0.5), 0.5)
        adjusted_roi = risk_adjusted_roi * momentum_multiplier

        return {
            "gross_roi": round(gross_roi, 4),
            "risk_adjusted_roi": round(risk_adjusted_roi, 4),
            "momentum_multiplier": round(momentum_multiplier, 4),
            "adjusted_roi": round(adjusted_roi, 4),
        }


class MarketingInsightsEngine:
    """High-level orchestrator combining all marketing intelligence modules."""

    def __init__(self) -> None:
        self.impact_calculator = TrendImpactCalculator()
        self.competitive_analyzer = CompetitiveAnalyzer()
        self.opportunity_identifier = ContentOpportunityIdentifier()
        self.roi_model = TrendROIModel()

    def build_insights(
        self,
        trend_metrics: TrendMetrics,
        competitors: Iterable[CompetitorProfile],
        adoption_cost: float,
        projected_revenue: float,
        risk_factor: float = 0.15,
    ) -> Dict[str, object]:
        """Generate a structured marketing insights report."""

        competitor_list = list(competitors)
        impact = self.impact_calculator.calculate(trend_metrics)
        competitor_benchmarks = self.competitive_analyzer.benchmark_against_competitors(
            trend_metrics, competitor_list
        )
        whitespace_scores = self.competitive_analyzer.identify_white_space(competitor_list)
        opportunities = self.opportunity_identifier.generate_opportunities(trend_metrics, whitespace_scores)
        roi_projection = self.roi_model.predict_roi(
            impact_score=impact["impact_score"],
            adoption_cost=adoption_cost,
            projected_revenue=projected_revenue,
            risk_factor=risk_factor,
        )

        return {
            "impact": impact,
            "competitive_analysis": competitor_benchmarks,
            "content_opportunities": [opportunity.__dict__ for opportunity in opportunities],
            "roi_projection": roi_projection,
        }
