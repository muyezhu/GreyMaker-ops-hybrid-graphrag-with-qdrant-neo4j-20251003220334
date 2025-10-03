"""
Test suite for marketing insights module.
"""

import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch, MagicMock
import numpy as np

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.marketing_insights import (
    MarketingInsightsEngine,
    TrendImpact,
    CompetitiveAnalysis,
    ContentOpportunity,
    ROIPrediction,
    analyze_trend_impact,
    get_content_opportunities,
    predict_trend_roi
)


class TestTrendImpact(unittest.TestCase):
    """Test TrendImpact dataclass."""
    
    def test_trend_impact_creation(self):
        """Test creating a TrendImpact instance."""
        impact = TrendImpact(
            trend_name="Test Trend",
            predicted_views=10000,
            engagement_rate=0.05,
            longevity_days=30,
            virality_score=75.0,
            audience_reach=7000,
            growth_velocity=5.0,
            peak_timing=datetime.now(),
            confidence=0.8
        )
        
        self.assertEqual(impact.trend_name, "Test Trend")
        self.assertEqual(impact.predicted_views, 10000)
        self.assertEqual(impact.engagement_rate, 0.05)
        self.assertEqual(impact.longevity_days, 30)
        self.assertIsInstance(impact.peak_timing, datetime)
    
    def test_trend_impact_to_dict(self):
        """Test converting TrendImpact to dictionary."""
        peak_time = datetime.now()
        impact = TrendImpact(
            trend_name="Test Trend",
            predicted_views=10000,
            engagement_rate=0.05,
            longevity_days=30,
            virality_score=75.0,
            audience_reach=7000,
            growth_velocity=5.0,
            peak_timing=peak_time,
            confidence=0.8
        )
        
        result = impact.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['trend_name'], "Test Trend")
        self.assertEqual(result['predicted_views'], 10000)
        self.assertEqual(result['peak_timing'], peak_time.isoformat())


class TestCompetitiveAnalysis(unittest.TestCase):
    """Test CompetitiveAnalysis dataclass."""
    
    def test_competitive_analysis_creation(self):
        """Test creating a CompetitiveAnalysis instance."""
        analysis = CompetitiveAnalysis(
            niche="Tech Reviews",
            competitor_count=25,
            market_saturation=0.5,
            entry_difficulty=0.6,
            differentiation_opportunities=["Quality", "Expertise"],
            competitor_strengths=["Established audience"],
            market_gaps=["Educational content"],
            recommended_strategy="Focus on education",
            timing_advantage="optimal"
        )
        
        self.assertEqual(analysis.niche, "Tech Reviews")
        self.assertEqual(analysis.competitor_count, 25)
        self.assertEqual(analysis.market_saturation, 0.5)
        self.assertEqual(analysis.timing_advantage, "optimal")


class TestContentOpportunity(unittest.TestCase):
    """Test ContentOpportunity dataclass."""
    
    def test_content_opportunity_creation(self):
        """Test creating a ContentOpportunity instance."""
        opportunity = ContentOpportunity(
            opportunity_id="opp_1",
            trend_combination=["Trend1", "Trend2"],
            content_type="video",
            target_audience="Gen Z",
            optimal_timing=datetime.now(),
            estimated_roi=3.5,
            effort_level="medium",
            success_probability=0.75,
            key_elements=["Hook", "Story"],
            risks=["Competition"]
        )
        
        self.assertEqual(opportunity.opportunity_id, "opp_1")
        self.assertEqual(len(opportunity.trend_combination), 2)
        self.assertEqual(opportunity.content_type, "video")
        self.assertEqual(opportunity.estimated_roi, 3.5)
    
    def test_content_opportunity_to_dict(self):
        """Test converting ContentOpportunity to dictionary."""
        timing = datetime.now()
        opportunity = ContentOpportunity(
            opportunity_id="opp_1",
            trend_combination=["Trend1"],
            content_type="short",
            target_audience="Millennials",
            optimal_timing=timing,
            estimated_roi=2.5,
            effort_level="low",
            success_probability=0.8,
            key_elements=["Quick tips"],
            risks=[]
        )
        
        result = opportunity.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['opportunity_id'], "opp_1")
        self.assertEqual(result['optimal_timing'], timing.isoformat())


class TestROIPrediction(unittest.TestCase):
    """Test ROIPrediction dataclass."""
    
    def test_roi_prediction_creation(self):
        """Test creating an ROIPrediction instance."""
        prediction = ROIPrediction(
            trend="Test Trend",
            investment_required={'time_hours': 10, 'money_dollars': 100},
            expected_returns={'views': 10000, 'revenue': 50},
            break_even_point=15,
            roi_percentage=150.0,
            confidence_interval=(100.0, 200.0),
            risk_factors=["Competition"],
            optimization_suggestions=["Post at peak times"]
        )
        
        self.assertEqual(prediction.trend, "Test Trend")
        self.assertEqual(prediction.roi_percentage, 150.0)
        self.assertEqual(prediction.break_even_point, 15)
        self.assertIsInstance(prediction.confidence_interval, tuple)


class TestMarketingInsightsEngine(unittest.TestCase):
    """Test MarketingInsightsEngine class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.engine = MarketingInsightsEngine()
    
    def test_engine_initialization(self):
        """Test engine initialization."""
        self.assertIsInstance(self.engine.trend_data, dict)
        self.assertIsInstance(self.engine.competitive_landscape, dict)
        self.assertIsInstance(self.engine.content_history, list)
    
    def test_calculate_trend_impact(self):
        """Test trend impact calculation."""
        impact = self.engine.calculate_trend_impact(
            "Test Trend",
            historical_data=[
                {'views': 5000, 'engagement': 0.04},
                {'views': 6000, 'engagement': 0.05}
            ]
        )
        
        self.assertIsInstance(impact, TrendImpact)
        self.assertEqual(impact.trend_name, "Test Trend")
        self.assertGreater(impact.predicted_views, 0)
        self.assertGreaterEqual(impact.engagement_rate, 0)
        self.assertLessEqual(impact.engagement_rate, 1)
        self.assertGreater(impact.longevity_days, 0)
    
    def test_calculate_trend_impact_with_market_factors(self):
        """Test trend impact calculation with market factors."""
        market_factors = {
            'seasonality': 1.2,
            'competition': 0.8
        }
        
        impact = self.engine.calculate_trend_impact(
            "Seasonal Trend",
            market_factors=market_factors
        )
        
        self.assertIsInstance(impact, TrendImpact)
        self.assertGreater(impact.predicted_views, 0)
    
    def test_analyze_competition(self):
        """Test competition analysis."""
        competitors = [
            {'name': 'Comp1', 'strength': 70},
            {'name': 'Comp2', 'strength': 60},
            {'name': 'Comp3', 'strength': 80}
        ]
        
        analysis = self.engine.analyze_competition(
            "Test Niche",
            competitors=competitors
        )
        
        self.assertIsInstance(analysis, CompetitiveAnalysis)
        self.assertEqual(analysis.niche, "Test Niche")
        self.assertEqual(analysis.competitor_count, 3)
        self.assertGreaterEqual(analysis.market_saturation, 0)
        self.assertLessEqual(analysis.market_saturation, 1)
        self.assertIn(analysis.timing_advantage, ["early", "optimal", "late"])
    
    def test_analyze_competition_no_competitors(self):
        """Test competition analysis with no competitors."""
        analysis = self.engine.analyze_competition("Empty Niche")
        
        self.assertIsInstance(analysis, CompetitiveAnalysis)
        self.assertEqual(analysis.competitor_count, 0)
        self.assertEqual(analysis.market_saturation, 0)
        self.assertEqual(analysis.timing_advantage, "early")
    
    def test_identify_content_opportunities(self):
        """Test content opportunity identification."""
        trends = ["Trend1", "Trend2", "Trend3"]
        
        opportunities = self.engine.identify_content_opportunities(trends)
        
        self.assertIsInstance(opportunities, list)
        self.assertGreater(len(opportunities), 0)
        
        for opp in opportunities:
            self.assertIsInstance(opp, ContentOpportunity)
            self.assertGreater(len(opp.trend_combination), 0)
            self.assertIn(opp.content_type, ["video", "short", "series", "live"])
            self.assertIn(opp.effort_level, ["low", "medium", "high"])
            self.assertGreaterEqual(opp.success_probability, 0)
            self.assertLessEqual(opp.success_probability, 1)
    
    def test_predict_roi(self):
        """Test ROI prediction."""
        investment = {
            'time_hours': 20,
            'money_dollars': 200
        }
        
        prediction = self.engine.predict_roi(
            "Test Trend",
            investment
        )
        
        self.assertIsInstance(prediction, ROIPrediction)
        self.assertEqual(prediction.trend, "Test Trend")
        self.assertIsInstance(prediction.roi_percentage, float)
        self.assertIsInstance(prediction.break_even_point, int)
        self.assertIsInstance(prediction.confidence_interval, tuple)
        self.assertEqual(len(prediction.confidence_interval), 2)
    
    def test_predict_roi_with_historical_data(self):
        """Test ROI prediction with historical performance."""
        investment = {
            'time_hours': 10,
            'money_dollars': 100
        }
        
        historical = [
            {'roi': 2.0},
            {'roi': 2.5},
            {'roi': 3.0}
        ]
        
        prediction = self.engine.predict_roi(
            "Historical Trend",
            investment,
            historical_performance=historical
        )
        
        self.assertIsInstance(prediction, ROIPrediction)
        self.assertIsInstance(prediction.expected_returns, dict)
        self.assertIn('views', prediction.expected_returns)
        self.assertIn('revenue', prediction.expected_returns)
    
    def test_generate_strategy_report(self):
        """Test strategy report generation."""
        trends = ["Trend1", "Trend2", "Trend3"]
        
        analysis = CompetitiveAnalysis(
            niche="Test",
            competitor_count=5,
            market_saturation=0.3,
            entry_difficulty=0.4,
            differentiation_opportunities=["Quality"],
            competitor_strengths=["Audience"],
            market_gaps=["Education"],
            recommended_strategy="Differentiate",
            timing_advantage="early"
        )
        
        opportunities = [
            ContentOpportunity(
                opportunity_id="1",
                trend_combination=["Trend1"],
                content_type="video",
                target_audience="Gen Z",
                optimal_timing=datetime.now(),
                estimated_roi=3.0,
                effort_level="medium",
                success_probability=0.7,
                key_elements=["Hook"],
                risks=[]
            )
        ]
        
        predictions = [
            ROIPrediction(
                trend="Trend1",
                investment_required={'time_hours': 10},
                expected_returns={'views': 10000},
                break_even_point=10,
                roi_percentage=200.0,
                confidence_interval=(150.0, 250.0),
                risk_factors=[],
                optimization_suggestions=["Optimize timing"]
            )
        ]
        
        report = self.engine.generate_strategy_report(
            trends, analysis, opportunities, predictions
        )
        
        self.assertIsInstance(report, dict)
        self.assertIn('executive_summary', report)
        self.assertIn('trend_analysis', report)
        self.assertIn('competitive_landscape', report)
        self.assertIn('top_opportunities', report)
        self.assertIn('roi_analysis', report)
        self.assertIn('action_plan', report)
        self.assertIn('risk_assessment', report)
        self.assertIn('success_metrics', report)
    
    def test_determine_audience(self):
        """Test audience determination."""
        audience = self.engine._determine_audience("Tech AI Trend", None)
        self.assertIsInstance(audience, str)
        self.assertIn("Tech", audience)
        
        audience = self.engine._determine_audience("Food Recipe", None)
        self.assertIsInstance(audience, str)
        self.assertIn("Food", audience)
    
    def test_generate_key_elements(self):
        """Test key elements generation."""
        elements = self.engine._generate_key_elements("Test Trend")
        
        self.assertIsInstance(elements, list)
        self.assertGreaterEqual(len(elements), 3)
        self.assertLessEqual(len(elements), 5)
        
        for element in elements:
            self.assertIsInstance(element, str)
    
    def test_identify_risks(self):
        """Test risk identification."""
        risks = self.engine._identify_risks("Test Trend", None)
        
        self.assertIsInstance(risks, list)
        self.assertGreaterEqual(len(risks), 1)
        self.assertLessEqual(len(risks), 3)
        
        for risk in risks:
            self.assertIsInstance(risk, str)


class TestConvenienceFunctions(unittest.TestCase):
    """Test convenience functions."""
    
    @patch('core.marketing_insights.MarketingInsightsEngine')
    def test_analyze_trend_impact_function(self, mock_engine_class):
        """Test analyze_trend_impact convenience function."""
        mock_engine = Mock()
        mock_engine_class.return_value = mock_engine
        
        mock_impact = TrendImpact(
            trend_name="Test",
            predicted_views=1000,
            engagement_rate=0.05,
            longevity_days=30,
            virality_score=70,
            audience_reach=700,
            growth_velocity=5,
            peak_timing=datetime.now(),
            confidence=0.8
        )
        mock_engine.calculate_trend_impact.return_value = mock_impact
        
        result = analyze_trend_impact("Test Trend")
        
        self.assertEqual(result, mock_impact)
        mock_engine.calculate_trend_impact.assert_called_once()
    
    @patch('core.marketing_insights.MarketingInsightsEngine')
    def test_get_content_opportunities_function(self, mock_engine_class):
        """Test get_content_opportunities convenience function."""
        mock_engine = Mock()
        mock_engine_class.return_value = mock_engine
        
        mock_opportunities = [
            ContentOpportunity(
                opportunity_id="1",
                trend_combination=["Trend1"],
                content_type="video",
                target_audience="Gen Z",
                optimal_timing=datetime.now(),
                estimated_roi=3.0,
                effort_level="medium",
                success_probability=0.7,
                key_elements=["Hook"],
                risks=[]
            )
        ]
        mock_engine.identify_content_opportunities.return_value = mock_opportunities
        
        result = get_content_opportunities(["Trend1", "Trend2"])
        
        self.assertEqual(result, mock_opportunities)
        mock_engine.identify_content_opportunities.assert_called_once()
    
    @patch('core.marketing_insights.MarketingInsightsEngine')
    def test_predict_trend_roi_function(self, mock_engine_class):
        """Test predict_trend_roi convenience function."""
        mock_engine = Mock()
        mock_engine_class.return_value = mock_engine
        
        mock_prediction = ROIPrediction(
            trend="Test",
            investment_required={'time_hours': 10},
            expected_returns={'views': 10000},
            break_even_point=10,
            roi_percentage=200.0,
            confidence_interval=(150.0, 250.0),
            risk_factors=[],
            optimization_suggestions=[]
        )
        mock_engine.predict_roi.return_value = mock_prediction
        
        result = predict_trend_roi("Test", {'time_hours': 10})
        
        self.assertEqual(result, mock_prediction)
        mock_engine.predict_roi.assert_called_once()


if __name__ == '__main__':
    unittest.main()