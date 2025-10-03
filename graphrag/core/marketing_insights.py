"""
Marketing Intelligence and Business Analytics Module.

This module provides marketing insights, trend impact calculations,
competitive analysis, and ROI predictions for content strategy.
"""

import logging
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
import numpy as np
from dataclasses import dataclass, field
import json
from collections import defaultdict

logger = logging.getLogger(__name__)


@dataclass
class TrendImpact:
    """Represents the impact metrics of a trend."""
    trend_name: str
    predicted_views: int
    engagement_rate: float  # 0-1 scale
    longevity_days: int
    virality_score: float  # 0-100 scale
    audience_reach: int
    growth_velocity: float  # % per day
    peak_timing: datetime
    confidence: float  # 0-1 scale
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            'trend_name': self.trend_name,
            'predicted_views': self.predicted_views,
            'engagement_rate': self.engagement_rate,
            'longevity_days': self.longevity_days,
            'virality_score': self.virality_score,
            'audience_reach': self.audience_reach,
            'growth_velocity': self.growth_velocity,
            'peak_timing': self.peak_timing.isoformat() if self.peak_timing else None,
            'confidence': self.confidence
        }


@dataclass
class CompetitiveAnalysis:
    """Competitive landscape analysis for a trend or niche."""
    niche: str
    competitor_count: int
    market_saturation: float  # 0-1 scale
    entry_difficulty: float  # 0-1 scale
    differentiation_opportunities: List[str]
    competitor_strengths: List[str]
    market_gaps: List[str]
    recommended_strategy: str
    timing_advantage: str  # "early", "optimal", "late"


@dataclass
class ContentOpportunity:
    """Represents a content opportunity based on trends and gaps."""
    opportunity_id: str
    trend_combination: List[str]
    content_type: str  # "video", "short", "series", "live"
    target_audience: str
    optimal_timing: datetime
    estimated_roi: float
    effort_level: str  # "low", "medium", "high"
    success_probability: float  # 0-1 scale
    key_elements: List[str]
    risks: List[str]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            'opportunity_id': self.opportunity_id,
            'trend_combination': self.trend_combination,
            'content_type': self.content_type,
            'target_audience': self.target_audience,
            'optimal_timing': self.optimal_timing.isoformat() if self.optimal_timing else None,
            'estimated_roi': self.estimated_roi,
            'effort_level': self.effort_level,
            'success_probability': self.success_probability,
            'key_elements': self.key_elements,
            'risks': self.risks
        }


@dataclass
class ROIPrediction:
    """ROI prediction for trend adoption."""
    trend: str
    investment_required: Dict[str, float]  # time, money, resources
    expected_returns: Dict[str, float]  # views, engagement, revenue
    break_even_point: int  # days
    roi_percentage: float
    confidence_interval: Tuple[float, float]
    risk_factors: List[str]
    optimization_suggestions: List[str]


class MarketingInsightsEngine:
    """Main engine for marketing intelligence and business analytics."""
    
    def __init__(self, trend_data: Optional[Dict] = None):
        """
        Initialize the marketing insights engine.
        
        Args:
            trend_data: Historical trend data for analysis
        """
        self.trend_data = trend_data or {}
        self.competitive_landscape = defaultdict(list)
        self.content_history = []
        
    def calculate_trend_impact(
        self,
        trend_name: str,
        historical_data: Optional[List[Dict]] = None,
        market_factors: Optional[Dict] = None
    ) -> TrendImpact:
        """
        Calculate comprehensive impact metrics for a trend.
        
        Args:
            trend_name: Name of the trend to analyze
            historical_data: Historical performance data
            market_factors: Current market conditions
            
        Returns:
            TrendImpact object with calculated metrics
        """
        logger.info(f"Calculating impact for trend: {trend_name}")
        
        # Simulate impact calculations based on available data
        base_views = 10000
        base_engagement = 0.05
        
        # Factor in historical performance if available
        if historical_data:
            avg_views = np.mean([d.get('views', 0) for d in historical_data])
            avg_engagement = np.mean([d.get('engagement', 0) for d in historical_data])
            base_views = int(avg_views * 1.2)  # Project 20% growth
            base_engagement = min(avg_engagement * 1.1, 1.0)
        
        # Apply market factors
        if market_factors:
            seasonality = market_factors.get('seasonality', 1.0)
            competition = market_factors.get('competition', 1.0)
            base_views = int(base_views * seasonality / competition)
        
        # Calculate metrics
        virality_score = min(np.random.normal(65, 15), 100)
        growth_velocity = max(np.random.normal(5, 2), 0.5)
        longevity = int(np.random.normal(30, 10))
        
        # Estimate peak timing
        days_to_peak = int(longevity * 0.3)  # Peak at 30% of lifecycle
        peak_timing = datetime.now() + timedelta(days=days_to_peak)
        
        # Calculate confidence based on data availability
        confidence = 0.5  # Base confidence
        if historical_data:
            confidence += 0.3
        if market_factors:
            confidence += 0.2
        
        return TrendImpact(
            trend_name=trend_name,
            predicted_views=base_views,
            engagement_rate=base_engagement,
            longevity_days=max(longevity, 7),
            virality_score=virality_score,
            audience_reach=int(base_views * 0.7),
            growth_velocity=growth_velocity,
            peak_timing=peak_timing,
            confidence=min(confidence, 1.0)
        )
    
    def analyze_competition(
        self,
        niche: str,
        competitors: Optional[List[Dict]] = None
    ) -> CompetitiveAnalysis:
        """
        Analyze competitive landscape for a niche or trend.
        
        Args:
            niche: The niche or trend category to analyze
            competitors: List of competitor data
            
        Returns:
            CompetitiveAnalysis object with insights
        """
        logger.info(f"Analyzing competition for niche: {niche}")
        
        # Default analysis if no competitor data
        if not competitors:
            competitors = []
        
        competitor_count = len(competitors)
        
        # Calculate market saturation (0-1 scale)
        saturation_threshold = 50  # Consider saturated above 50 competitors
        market_saturation = min(competitor_count / saturation_threshold, 1.0)
        
        # Calculate entry difficulty based on saturation and competitor strength
        avg_strength = np.mean([c.get('strength', 50) for c in competitors]) if competitors else 30
        entry_difficulty = (market_saturation * 0.6 + (avg_strength / 100) * 0.4)
        
        # Identify opportunities and gaps
        differentiation_opportunities = [
            "Focus on underserved sub-niches",
            "Innovative content format",
            "Unique perspective or expertise",
            "Better production quality",
            "Consistent posting schedule"
        ][:3]  # Top 3 opportunities
        
        competitor_strengths = [
            "Established audience base",
            "High engagement rates",
            "Professional production"
        ] if competitor_count > 10 else ["Limited competition"]
        
        market_gaps = [
            "Educational content angle",
            "Behind-the-scenes perspective",
            "Interactive content formats",
            "Cross-platform integration"
        ][:2]  # Top 2 gaps
        
        # Determine timing advantage
        if market_saturation < 0.3:
            timing_advantage = "early"
            recommended_strategy = "First-mover advantage - establish authority quickly"
        elif market_saturation < 0.7:
            timing_advantage = "optimal"
            recommended_strategy = "Differentiate with unique value proposition"
        else:
            timing_advantage = "late"
            recommended_strategy = "Focus on underserved micro-niches or superior quality"
        
        return CompetitiveAnalysis(
            niche=niche,
            competitor_count=competitor_count,
            market_saturation=market_saturation,
            entry_difficulty=entry_difficulty,
            differentiation_opportunities=differentiation_opportunities,
            competitor_strengths=competitor_strengths,
            market_gaps=market_gaps,
            recommended_strategy=recommended_strategy,
            timing_advantage=timing_advantage
        )
    
    def identify_content_opportunities(
        self,
        trends: List[str],
        user_profile: Optional[Dict] = None,
        market_data: Optional[Dict] = None
    ) -> List[ContentOpportunity]:
        """
        Identify content opportunities based on trends and market analysis.
        
        Args:
            trends: List of current/emerging trends
            user_profile: Creator's profile and capabilities
            market_data: Market conditions and audience data
            
        Returns:
            List of ContentOpportunity objects
        """
        logger.info(f"Identifying content opportunities for {len(trends)} trends")
        
        opportunities = []
        
        # Generate opportunities by combining trends
        for i, primary_trend in enumerate(trends[:5]):  # Limit to top 5 trends
            # Single trend opportunity
            opp_id = f"opp_{i+1}_single"
            
            content_types = ["video", "short", "series", "live"]
            selected_type = np.random.choice(content_types)
            
            # Determine effort based on content type
            effort_map = {
                "short": "low",
                "video": "medium",
                "series": "high",
                "live": "medium"
            }
            
            opportunity = ContentOpportunity(
                opportunity_id=opp_id,
                trend_combination=[primary_trend],
                content_type=selected_type,
                target_audience=self._determine_audience(primary_trend, user_profile),
                optimal_timing=datetime.now() + timedelta(days=np.random.randint(1, 7)),
                estimated_roi=np.random.uniform(1.5, 5.0),
                effort_level=effort_map[selected_type],
                success_probability=np.random.uniform(0.6, 0.9),
                key_elements=self._generate_key_elements(primary_trend),
                risks=self._identify_risks(primary_trend, market_data)
            )
            opportunities.append(opportunity)
            
            # Trend combination opportunity
            if i < len(trends) - 1:
                secondary_trend = trends[i + 1]
                combo_id = f"opp_{i+1}_combo"
                
                combo_opportunity = ContentOpportunity(
                    opportunity_id=combo_id,
                    trend_combination=[primary_trend, secondary_trend],
                    content_type="series",  # Series work well for combinations
                    target_audience=self._determine_audience(primary_trend, user_profile),
                    optimal_timing=datetime.now() + timedelta(days=np.random.randint(3, 10)),
                    estimated_roi=np.random.uniform(2.0, 7.0),  # Higher potential ROI
                    effort_level="high",
                    success_probability=np.random.uniform(0.5, 0.8),
                    key_elements=self._generate_key_elements(f"{primary_trend}+{secondary_trend}"),
                    risks=self._identify_risks(primary_trend, market_data) + ["Complexity in execution"]
                )
                opportunities.append(combo_opportunity)
        
        # Sort by estimated ROI
        opportunities.sort(key=lambda x: x.estimated_roi, reverse=True)
        
        return opportunities[:10]  # Return top 10 opportunities
    
    def predict_roi(
        self,
        trend: str,
        investment: Dict[str, float],
        historical_performance: Optional[List[Dict]] = None
    ) -> ROIPrediction:
        """
        Predict ROI for adopting a specific trend.
        
        Args:
            trend: Trend to analyze
            investment: Required investment (time_hours, money_dollars, etc.)
            historical_performance: Past performance data
            
        Returns:
            ROIPrediction object with detailed ROI analysis
        """
        logger.info(f"Predicting ROI for trend: {trend}")
        
        # Calculate expected returns based on investment
        time_invested = investment.get('time_hours', 10)
        money_invested = investment.get('money_dollars', 100)
        
        # Base return calculations
        base_view_return = time_invested * 1000  # 1000 views per hour invested
        base_engagement_return = 0.05  # 5% engagement rate
        
        # Adjust based on historical data
        if historical_performance:
            avg_performance = np.mean([p.get('roi', 1.0) for p in historical_performance])
            base_view_return *= avg_performance
        
        # Calculate revenue potential (simplified model)
        cpm = 5.0  # $5 per 1000 views
        revenue_potential = (base_view_return / 1000) * cpm
        
        # Calculate ROI
        total_investment = money_invested + (time_invested * 25)  # Value time at $25/hour
        total_return = revenue_potential
        roi_percentage = ((total_return - total_investment) / total_investment) * 100
        
        # Calculate break-even point
        daily_return = total_return / 30  # Assume 30-day period
        daily_cost = total_investment / 30
        break_even_days = int(total_investment / daily_return) if daily_return > 0 else 999
        
        # Confidence interval (simplified)
        confidence_range = roi_percentage * 0.3  # 30% confidence range
        confidence_interval = (
            roi_percentage - confidence_range,
            roi_percentage + confidence_range
        )
        
        # Identify risk factors
        risk_factors = []
        if roi_percentage < 0:
            risk_factors.append("Negative ROI expected")
        if break_even_days > 60:
            risk_factors.append("Long break-even period")
        if not historical_performance:
            risk_factors.append("Limited historical data")
        
        # Generate optimization suggestions
        optimization_suggestions = [
            "Focus on high-engagement time slots",
            "Optimize content length for platform algorithms",
            "Use trending audio and hashtags",
            "Collaborate with other creators",
            "Repurpose content across platforms"
        ][:3]
        
        return ROIPrediction(
            trend=trend,
            investment_required=investment,
            expected_returns={
                'views': int(base_view_return),
                'engagement_rate': base_engagement_return,
                'revenue': revenue_potential
            },
            break_even_point=break_even_days,
            roi_percentage=roi_percentage,
            confidence_interval=confidence_interval,
            risk_factors=risk_factors,
            optimization_suggestions=optimization_suggestions
        )
    
    def _determine_audience(self, trend: str, user_profile: Optional[Dict]) -> str:
        """Determine target audience for a trend."""
        # Simplified audience determination
        audiences = [
            "Gen Z (13-24)",
            "Millennials (25-40)",
            "Gen X (41-56)",
            "Mixed Demographics",
            "Niche Enthusiasts"
        ]
        
        # Could be enhanced with actual trend analysis
        if "tech" in trend.lower() or "ai" in trend.lower():
            return "Tech-savvy Millennials"
        elif "food" in trend.lower() or "recipe" in trend.lower():
            return "Food Enthusiasts (All Ages)"
        elif "fashion" in trend.lower() or "style" in trend.lower():
            return "Fashion-forward Gen Z"
        else:
            return np.random.choice(audiences)
    
    def _generate_key_elements(self, trend: str) -> List[str]:
        """Generate key elements for content success."""
        elements = [
            "Strong hook in first 3 seconds",
            "Clear value proposition",
            "High-quality visuals",
            "Engaging storytelling",
            "Call-to-action",
            "Trending music/sounds",
            "Relatable content",
            "Educational value",
            "Entertainment factor",
            "Emotional connection"
        ]
        
        # Select 3-5 random elements
        num_elements = np.random.randint(3, 6)
        return list(np.random.choice(elements, num_elements, replace=False))
    
    def _identify_risks(self, trend: str, market_data: Optional[Dict]) -> List[str]:
        """Identify risks associated with a trend."""
        risks = []
        
        # Common risks
        potential_risks = [
            "Market saturation",
            "Trend may be short-lived",
            "High competition",
            "Platform algorithm changes",
            "Audience fatigue",
            "Content moderation issues",
            "Resource intensive",
            "Requires specific expertise"
        ]
        
        # Select 1-3 risks
        num_risks = np.random.randint(1, 4)
        return list(np.random.choice(potential_risks, num_risks, replace=False))
    
    def generate_strategy_report(
        self,
        trends: List[str],
        competitive_analysis: CompetitiveAnalysis,
        opportunities: List[ContentOpportunity],
        roi_predictions: List[ROIPrediction]
    ) -> Dict[str, Any]:
        """
        Generate comprehensive marketing strategy report.
        
        Args:
            trends: List of analyzed trends
            competitive_analysis: Competition analysis results
            opportunities: Identified content opportunities
            roi_predictions: ROI predictions for trends
            
        Returns:
            Dictionary containing the full strategy report
        """
        logger.info("Generating comprehensive strategy report")
        
        # Calculate summary metrics
        avg_roi = np.mean([r.roi_percentage for r in roi_predictions]) if roi_predictions else 0
        best_opportunity = max(opportunities, key=lambda x: x.estimated_roi) if opportunities else None
        total_opportunities = len(opportunities)
        
        report = {
            'generated_at': datetime.now().isoformat(),
            'executive_summary': {
                'total_trends_analyzed': len(trends),
                'market_position': competitive_analysis.timing_advantage,
                'average_expected_roi': f"{avg_roi:.1f}%",
                'total_opportunities': total_opportunities,
                'recommended_focus': best_opportunity.trend_combination if best_opportunity else []
            },
            'trend_analysis': {
                'trending_now': trends[:3] if len(trends) >= 3 else trends,
                'emerging_soon': trends[3:6] if len(trends) > 3 else [],
                'long_term_potential': trends[6:] if len(trends) > 6 else []
            },
            'competitive_landscape': {
                'market_saturation': competitive_analysis.market_saturation,
                'entry_difficulty': competitive_analysis.entry_difficulty,
                'key_differentiators': competitive_analysis.differentiation_opportunities,
                'strategy': competitive_analysis.recommended_strategy
            },
            'top_opportunities': [opp.to_dict() for opp in opportunities[:5]],
            'roi_analysis': {
                'predictions': [
                    {
                        'trend': r.trend,
                        'roi_percentage': r.roi_percentage,
                        'break_even_days': r.break_even_point,
                        'confidence': r.confidence_interval
                    }
                    for r in roi_predictions[:5]
                ],
                'optimization_tips': roi_predictions[0].optimization_suggestions if roi_predictions else []
            },
            'action_plan': self._generate_action_plan(
                opportunities[:3],
                competitive_analysis
            ),
            'risk_assessment': self._compile_risks(roi_predictions),
            'success_metrics': {
                'kpis': [
                    'View count growth rate',
                    'Engagement rate improvement',
                    'Follower acquisition cost',
                    'Content ROI',
                    'Trend adoption speed'
                ],
                'targets': {
                    '30_days': 'Establish presence in 2 trending topics',
                    '60_days': 'Achieve 50% ROI on content investment',
                    '90_days': 'Build authority in chosen niche'
                }
            }
        }
        
        return report
    
    def _generate_action_plan(
        self,
        opportunities: List[ContentOpportunity],
        competitive_analysis: CompetitiveAnalysis
    ) -> List[Dict[str, Any]]:
        """Generate actionable steps based on analysis."""
        action_plan = []
        
        for i, opp in enumerate(opportunities, 1):
            action = {
                'priority': i,
                'action': f"Create {opp.content_type} content for {', '.join(opp.trend_combination)}",
                'timeline': opp.optimal_timing.strftime('%Y-%m-%d') if opp.optimal_timing else 'ASAP',
                'effort': opp.effort_level,
                'expected_roi': f"{opp.estimated_roi:.1f}x",
                'key_success_factors': opp.key_elements[:3]
            }
            action_plan.append(action)
        
        # Add competitive strategy action
        action_plan.append({
            'priority': len(opportunities) + 1,
            'action': competitive_analysis.recommended_strategy,
            'timeline': 'Ongoing',
            'effort': 'medium',
            'expected_roi': 'Long-term growth',
            'key_success_factors': competitive_analysis.differentiation_opportunities[:2]
        })
        
        return action_plan
    
    def _compile_risks(self, roi_predictions: List[ROIPrediction]) -> Dict[str, List[str]]:
        """Compile and categorize risks from ROI predictions."""
        all_risks = []
        for pred in roi_predictions:
            all_risks.extend(pred.risk_factors)
        
        # Categorize risks
        high_risks = [r for r in all_risks if 'negative' in r.lower() or 'long' in r.lower()]
        medium_risks = [r for r in all_risks if r not in high_risks]
        
        return {
            'high': list(set(high_risks))[:3],
            'medium': list(set(medium_risks))[:3],
            'mitigation_strategies': [
                'Diversify content across multiple trends',
                'Start with low-investment content tests',
                'Monitor performance metrics closely',
                'Maintain flexibility to pivot quickly'
            ]
        }


# Convenience functions for external use
def analyze_trend_impact(trend_name: str, **kwargs) -> TrendImpact:
    """Quick function to analyze a single trend's impact."""
    engine = MarketingInsightsEngine()
    return engine.calculate_trend_impact(trend_name, **kwargs)


def get_content_opportunities(trends: List[str], **kwargs) -> List[ContentOpportunity]:
    """Quick function to get content opportunities."""
    engine = MarketingInsightsEngine()
    return engine.identify_content_opportunities(trends, **kwargs)


def predict_trend_roi(trend: str, investment: Dict[str, float], **kwargs) -> ROIPrediction:
    """Quick function to predict ROI for a trend."""
    engine = MarketingInsightsEngine()
    return engine.predict_roi(trend, investment, **kwargs)