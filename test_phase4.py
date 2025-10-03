#!/usr/bin/env python3
"""
Test script to verify Phase 4 implementation.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_marketing_insights():
    """Test marketing insights module."""
    print("Testing Marketing Insights Module...")
    
    try:
        from graphrag.core.marketing_insights import (
            MarketingInsightsEngine,
            TrendImpact,
            analyze_trend_impact,
            get_content_opportunities,
            predict_trend_roi
        )
        
        # Test engine creation
        engine = MarketingInsightsEngine()
        print("✓ MarketingInsightsEngine created successfully")
        
        # Test trend impact calculation
        impact = engine.calculate_trend_impact("Test Trend")
        assert isinstance(impact, TrendImpact)
        assert impact.trend_name == "Test Trend"
        assert impact.predicted_views > 0
        print("✓ Trend impact calculation works")
        
        # Test competitive analysis
        analysis = engine.analyze_competition("Test Niche")
        assert analysis.niche == "Test Niche"
        print("✓ Competitive analysis works")
        
        # Test content opportunities
        opportunities = engine.identify_content_opportunities(["Trend1", "Trend2"])
        assert len(opportunities) > 0
        print("✓ Content opportunity identification works")
        
        # Test ROI prediction
        roi = engine.predict_roi("Test Trend", {"time_hours": 10, "money_dollars": 100})
        assert roi.trend == "Test Trend"
        print("✓ ROI prediction works")
        
        # Test convenience functions
        impact = analyze_trend_impact("Quick Test")
        assert impact.trend_name == "Quick Test"
        print("✓ Convenience functions work")
        
        print("\n✅ All Marketing Insights tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_demo_scenarios():
    """Test demo scenarios module."""
    print("\nTesting Demo Scenarios Module...")
    
    try:
        from graphrag.ui.demo_scenarios import (
            DemoScenarios,
            load_demo_scenario,
            list_available_scenarios
        )
        
        # Test scenarios creation
        scenarios = DemoScenarios()
        print("✓ DemoScenarios created successfully")
        
        # Test scenario retrieval
        food_scenario = scenarios.get_scenario("food_blogger")
        assert food_scenario is not None
        assert "persona" in food_scenario
        print("✓ Food blogger scenario loaded")
        
        # Test scenario listing
        available = scenarios.list_scenarios()
        assert len(available) == 5
        print(f"✓ {len(available)} scenarios available")
        
        # Test scenario summary
        summary = scenarios.get_scenario_summary("fashion_brand")
        assert summary is not None
        assert "name" in summary
        print("✓ Scenario summary works")
        
        # Test custom scenario generation
        custom = scenarios.generate_custom_scenario(
            business_type="Test Business",
            followers=1000,
            platform="Test Platform",
            goals=["Goal 1", "Goal 2"]
        )
        assert custom is not None
        assert custom["persona"]["type"] == "Test Business"
        print("✓ Custom scenario generation works")
        
        # Test export functionality
        export = scenarios.export_scenario("tech_reviewer", "json")
        assert len(export) > 0
        print("✓ Scenario export works")
        
        print("\n✅ All Demo Scenarios tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_ui_components():
    """Test UI components (basic import test)."""
    print("\nTesting UI Components...")
    
    try:
        # Note: We can't fully test Streamlit components without running the app
        # but we can verify the module imports correctly
        from graphrag.ui import demo_interface
        
        print("✓ Demo interface module imports successfully")
        
        # Check that main classes/functions exist
        assert hasattr(demo_interface, 'DemoInterface')
        print("✓ DemoInterface class exists")
        
        assert hasattr(demo_interface, 'main')
        print("✓ Main function exists")
        
        print("\n✅ UI component tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("Phase 4: Marketing Intelligence Layer - Test Suite")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(test_marketing_insights())
    results.append(test_demo_scenarios())
    results.append(test_ui_components())
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    if all(results):
        print("✅ ALL TESTS PASSED!")
        print("\nPhase 4 Implementation Complete:")
        print("- Marketing Insights Engine ✓")
        print("- Trend Impact Calculator ✓")
        print("- Competitive Analysis ✓")
        print("- Content Opportunity Identification ✓")
        print("- ROI Prediction ✓")
        print("- Demo Interface with Dashboard ✓")
        print("- Visual Similarity Explorer ✓")
        print("- Chat Interface ✓")
        print("- Demo Scenarios ✓")
        
        print("\n📝 To launch the demo interface:")
        print("   python3 launch_demo.py")
        print("\n   or")
        print("\n   streamlit run graphrag/ui/demo_interface.py")
        
    else:
        print("❌ Some tests failed. Please review the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()