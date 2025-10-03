"""Interactive demo interface scaffolding for marketing intelligence."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Dict, Iterable, List, Optional

from .marketing_insights import (
    CompetitorProfile,
    ContentOpportunity,
    MarketingInsightsEngine,
    TrendMetrics,
)


@dataclass
class TimelinePoint:
    """Represents a single point on the trend timeline."""

    timestamp: datetime
    volume: int
    sentiment: float


@dataclass
class TrendSection:
    """Collection of trends for a dashboard section."""

    title: str
    trends: List[Dict[str, object]] = field(default_factory=list)

    def add_trend(self, name: str, impact_score: float, summary: str) -> None:
        self.trends.append(
            {
                "name": name,
                "impact_score": round(impact_score, 4),
                "summary": summary,
            }
        )


class TrendTimelineBuilder:
    """Utility for building timeline visualisations."""

    def __init__(self, window_days: int = 14) -> None:
        self.window_days = window_days

    def build(self, base_volume: int, acceleration: float) -> List[TimelinePoint]:
        """Generate a synthetic timeline for demo purposes."""

        now = datetime.utcnow()
        timeline: List[TimelinePoint] = []
        for offset in range(self.window_days):
            timestamp = now - timedelta(days=self.window_days - offset)
            volume = max(int(base_volume * (1 + acceleration) ** offset), 0)
            sentiment = min(1.0, max(-1.0, 0.2 + acceleration * 0.1 * offset))
            timeline.append(TimelinePoint(timestamp=timestamp, volume=volume, sentiment=sentiment))
        return timeline


class TrendDashboard:
    """Aggregates data for the trend dashboard demo."""

    def __init__(self, insights_engine: Optional[MarketingInsightsEngine] = None) -> None:
        self.insights_engine = insights_engine or MarketingInsightsEngine()
        self.timeline_builder = TrendTimelineBuilder()

    def build_dashboard(
        self,
        trend_name: str,
        metrics: TrendMetrics,
        emerging_metrics: Iterable[TrendMetrics],
    ) -> Dict[str, object]:
        """Build dashboard payload including timeline and section splits."""

        insights = self.insights_engine.impact_calculator.calculate(metrics)
        timeline = [
            point.__dict__
            for point in self.timeline_builder.build(metrics.views // 10_000, metrics.velocity)
        ]

        trending_now = TrendSection(title="Trending Now")
        trending_now.add_trend(
            trend_name,
            insights["impact_score"],
            "High engagement and acceleration detected",
        )

        emerging_section = TrendSection(title="Emerging Soon")
        for idx, emerging in enumerate(emerging_metrics, start=1):
            impact = self.insights_engine.impact_calculator.calculate(emerging)
            emerging_section.add_trend(
                f"Emerging Trend {idx}",
                impact["impact_score"],
                "Momentum building with positive sentiment",
            )

        return {
            "trend_name": trend_name,
            "timeline": timeline,
            "sections": [trending_now.__dict__, emerging_section.__dict__],
        }


class VisualSimilarityExplorer:
    """Mock visual similarity exploration tool for the demo."""

    def __init__(self) -> None:
        self.embedding_store: Dict[str, List[float]] = {}

    def add_asset(self, asset_id: str, embedding: Iterable[float]) -> None:
        self.embedding_store[asset_id] = [float(value) for value in embedding]

    def find_similar(self, query_embedding: Iterable[float], top_k: int = 3) -> List[str]:
        query = list(query_embedding)
        scored_assets: List[tuple[str, float]] = []
        for asset_id, embedding in self.embedding_store.items():
            score = 0.0
            for a, b in zip(query, embedding):
                score += a * b
            scored_assets.append((asset_id, score))
        scored_assets.sort(key=lambda item: item[1], reverse=True)
        return [asset for asset, _ in scored_assets[:top_k]]


class ChatInterface:
    """Simple rule-based chat interface to demonstrate natural language queries."""

    def __init__(self, insights_engine: Optional[MarketingInsightsEngine] = None) -> None:
        self.insights_engine = insights_engine or MarketingInsightsEngine()

    def respond(self, message: str, trend_metrics: TrendMetrics) -> str:
        """Provide a canned response based on the query intent."""

        normalized_message = message.lower()
        if "roi" in normalized_message:
            roi = self.insights_engine.roi_model.predict_roi(
                impact_score=0.65,
                adoption_cost=50_000,
                projected_revenue=120_000,
            )
            return (
                "Adopting this trend could yield an adjusted ROI of "
                f"{roi['adjusted_roi']:.2f}, factoring in risk and trend momentum."
            )
        if "impact" in normalized_message or "score" in normalized_message:
            impact = self.insights_engine.impact_calculator.calculate(trend_metrics)
            return (
                f"Current impact score is {impact['impact_score']:.2f} with engagement contribution "
                f"of {impact['engagement_component']:.2f}."
            )
        if "opportunit" in normalized_message:
            whitespace = {"short-form": 0.7, "long-form": 0.4, "live": 0.6}
            opportunities = self.insights_engine.opportunity_identifier.generate_opportunities(
                trend_metrics, whitespace
            )
            if not opportunities:
                return "I don't have enough data to recommend a content format right now."
            top = opportunities[0]
            return (
                f"Consider focusing on {top.format} content; {top.rationale}. Expected lift: {top.expected_lift}%."
            )
        return "Let me know if you need projections, impact scores, or content opportunities."


class DemoScenarioBuilder:
    """Generate demo scenarios for showcasing capabilities."""

    def __init__(self, insights_engine: Optional[MarketingInsightsEngine] = None) -> None:
        self.insights_engine = insights_engine or MarketingInsightsEngine()

    def whats_about_to_trend(
        self,
        metrics: TrendMetrics,
        competitors: Iterable[CompetitorProfile],
        adoption_cost: float,
        projected_revenue: float,
    ) -> Dict[str, object]:
        """Scenario: highlight emerging trends with predicted momentum."""

        competitor_list = list(competitors)
        insights = self.insights_engine.build_insights(
            trend_metrics=metrics,
            competitors=competitor_list,
            adoption_cost=adoption_cost,
            projected_revenue=projected_revenue,
        )
        return {
            "headline": "What's About to Trend?",
            "impact_score": insights["impact"]["impact_score"],
            "adjusted_roi": insights["roi_projection"]["adjusted_roi"],
            "content_opportunities": insights["content_opportunities"][:3],
            "competitive_highlights": insights["competitive_analysis"],
        }

    def trend_anatomy(self, timeline: Iterable[TimelinePoint]) -> Dict[str, object]:
        """Scenario: deep dive on the building blocks of a trend."""

        timeline_list = list(timeline)
        if not timeline_list:
            return {"headline": "Trend Anatomy", "insights": []}

        peak_point = max(timeline_list, key=lambda point: point.volume)
        avg_sentiment = sum(point.sentiment for point in timeline_list) / len(timeline_list)
        return {
            "headline": "Trend Anatomy",
            "peak_volume": peak_point.volume,
            "peak_timestamp": peak_point.timestamp.isoformat(),
            "average_sentiment": round(avg_sentiment, 3),
        }

    def find_my_niche(self, opportunities: Iterable[ContentOpportunity]) -> Dict[str, object]:
        """Scenario: align brand with the highest-fit content opportunities."""

        sorted_opportunities = sorted(opportunities, key=lambda opp: opp.expected_lift, reverse=True)
        top_three = [opp.__dict__ for opp in sorted_opportunities[:3]]
        return {
            "headline": "Find My Niche",
            "recommended_opportunities": top_three,
        }

    def content_recommendation_engine(
        self,
        trend_metrics: TrendMetrics,
        opportunities: Iterable[ContentOpportunity],
    ) -> Dict[str, object]:
        """Scenario: personalized recommendation list for content teams."""

        normalized = trend_metrics.normalized()
        prioritized = sorted(opportunities, key=lambda opp: opp.expected_lift, reverse=True)
        recommendations = []
        for opportunity in prioritized:
            recommendations.append(
                {
                    "format": opportunity.format,
                    "message": (
                        f"Pair {opportunity.format} with influencer collaborations"
                        if normalized.engagement_rate > 0.6
                        else f"Test {opportunity.format} with A/B creative trials"
                    ),
                    "expected_lift": opportunity.expected_lift,
                }
            )
        return {
            "headline": "Content Recommendation Engine",
            "recommendations": recommendations,
        }
