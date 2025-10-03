"""
Demo Scenarios for Marketing Intelligence System.

This module provides pre-configured scenarios to showcase
the system's capabilities in various use cases.
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import random
import json


class DemoScenarios:
    """Pre-configured demo scenarios for showcasing system capabilities."""
    
    def __init__(self):
        """Initialize demo scenarios."""
        self.scenarios = {
            "food_blogger": self._create_food_blogger_scenario(),
            "fashion_brand": self._create_fashion_brand_scenario(),
            "tech_reviewer": self._create_tech_reviewer_scenario(),
            "fitness_coach": self._create_fitness_coach_scenario(),
            "small_business": self._create_small_business_scenario()
        }
    
    def _create_food_blogger_scenario(self) -> Dict[str, Any]:
        """Create a food blogger scenario."""
        return {
            "persona": {
                "name": "Sarah's Kitchen",
                "type": "Food Content Creator",
                "followers": 45000,
                "platform": "Multi-platform",
                "expertise": ["Vegan recipes", "Quick meals", "Meal prep"],
                "goals": ["Grow to 100K followers", "Launch cookbook", "Brand partnerships"]
            },
            "current_trends": [
                {
                    "name": "15-Minute Meals",
                    "relevance": 95,
                    "competition": "Medium",
                    "opportunity": "Create speed-cooking series"
                },
                {
                    "name": "Air Fryer Everything",
                    "relevance": 88,
                    "competition": "High",
                    "opportunity": "Focus on unique recipes"
                },
                {
                    "name": "Fermented Foods DIY",
                    "relevance": 76,
                    "competition": "Low",
                    "opportunity": "Educational content niche"
                },
                {
                    "name": "Zero-Waste Cooking",
                    "relevance": 82,
                    "competition": "Low",
                    "opportunity": "Sustainability angle"
                }
            ],
            "predictions": [
                {
                    "trend": "Functional Foods",
                    "timeline": "2-3 weeks",
                    "confidence": 85,
                    "action": "Start creating gut-health focused content"
                },
                {
                    "trend": "Regional Fusion Cuisine",
                    "timeline": "1 month",
                    "confidence": 78,
                    "action": "Experiment with cultural mashups"
                }
            ],
            "content_calendar": [
                {
                    "date": "Tomorrow",
                    "content": "Quick Vegan Breakfast Series Part 1",
                    "format": "Short-form video",
                    "trend_alignment": ["15-Minute Meals", "Plant-based"]
                },
                {
                    "date": "In 3 days",
                    "content": "Air Fryer Veggie Chips Tutorial",
                    "format": "Long-form video",
                    "trend_alignment": ["Air Fryer Everything", "Healthy Snacks"]
                },
                {
                    "date": "Next week",
                    "content": "Zero-Waste Week Challenge",
                    "format": "Series",
                    "trend_alignment": ["Zero-Waste Cooking", "Sustainability"]
                }
            ],
            "roi_analysis": {
                "current_strategy": {
                    "investment": "$500/month",
                    "time": "30 hours/week",
                    "return": "3.2x",
                    "growth_rate": "8%/month"
                },
                "optimized_strategy": {
                    "investment": "$500/month",
                    "time": "25 hours/week",
                    "return": "4.8x",
                    "growth_rate": "15%/month",
                    "changes": [
                        "Focus on trending topics",
                        "Optimize posting times",
                        "Increase short-form content"
                    ]
                }
            },
            "competitive_insights": {
                "main_competitors": 5,
                "market_position": "Rising Star",
                "differentiators": [
                    "Quick, accessible recipes",
                    "Strong vegan focus",
                    "Engaging personality"
                ],
                "threats": [
                    "Saturated quick-recipe market",
                    "Need for equipment investment"
                ],
                "opportunities": [
                    "Fermented foods education gap",
                    "Sustainability niche growing",
                    "Regional cuisine underserved"
                ]
            }
        }
    
    def _create_fashion_brand_scenario(self) -> Dict[str, Any]:
        """Create a fashion brand scenario."""
        return {
            "persona": {
                "name": "Urban Thread Co.",
                "type": "Sustainable Fashion Brand",
                "followers": 120000,
                "platform": "Instagram, TikTok, YouTube",
                "expertise": ["Sustainable materials", "Minimalist design", "Ethical production"],
                "goals": ["Launch new collection", "Increase sales 50%", "Build community"]
            },
            "current_trends": [
                {
                    "name": "Dopamine Dressing",
                    "relevance": 92,
                    "competition": "Medium",
                    "opportunity": "Bright sustainable pieces"
                },
                {
                    "name": "Gender-Neutral Fashion",
                    "relevance": 87,
                    "competition": "Low",
                    "opportunity": "Expand product line"
                },
                {
                    "name": "Vintage Revival",
                    "relevance": 79,
                    "competition": "High",
                    "opportunity": "Upcycling collaborations"
                },
                {
                    "name": "Tech-Integrated Clothing",
                    "relevance": 71,
                    "competition": "Very Low",
                    "opportunity": "Innovation leadership"
                }
            ],
            "predictions": [
                {
                    "trend": "Digital Fashion Shows",
                    "timeline": "1-2 months",
                    "confidence": 88,
                    "action": "Plan virtual collection launch"
                },
                {
                    "trend": "Clothing Rental Services",
                    "timeline": "3 months",
                    "confidence": 76,
                    "action": "Explore rental model"
                }
            ],
            "content_calendar": [
                {
                    "date": "This week",
                    "content": "Behind-the-scenes: Sustainable Production",
                    "format": "Instagram Stories",
                    "trend_alignment": ["Transparency", "Sustainability"]
                },
                {
                    "date": "Next week",
                    "content": "Dopamine Dressing Lookbook",
                    "format": "Photo series + Reels",
                    "trend_alignment": ["Dopamine Dressing", "Spring Collection"]
                },
                {
                    "date": "In 2 weeks",
                    "content": "Gender-Neutral Capsule Collection",
                    "format": "YouTube launch video",
                    "trend_alignment": ["Gender-Neutral Fashion", "Inclusivity"]
                }
            ],
            "roi_analysis": {
                "current_strategy": {
                    "investment": "$2000/month",
                    "time": "40 hours/week",
                    "return": "2.8x",
                    "growth_rate": "12%/month"
                },
                "optimized_strategy": {
                    "investment": "$2000/month",
                    "time": "35 hours/week",
                    "return": "4.2x",
                    "growth_rate": "20%/month",
                    "changes": [
                        "User-generated content campaigns",
                        "Influencer collaborations",
                        "Live shopping events"
                    ]
                }
            },
            "competitive_insights": {
                "main_competitors": 12,
                "market_position": "Challenger Brand",
                "differentiators": [
                    "True sustainability commitment",
                    "Transparent supply chain",
                    "Community-driven design"
                ],
                "threats": [
                    "Greenwashing competitors",
                    "Price sensitivity",
                    "Fast fashion dominance"
                ],
                "opportunities": [
                    "Tech-fashion intersection",
                    "Rental market entry",
                    "B2B sustainable uniforms"
                ]
            }
        }
    
    def _create_tech_reviewer_scenario(self) -> Dict[str, Any]:
        """Create a tech reviewer scenario."""
        return {
            "persona": {
                "name": "TechSavvy Reviews",
                "type": "Tech Content Creator",
                "followers": 250000,
                "platform": "YouTube, Twitter, Blog",
                "expertise": ["Consumer electronics", "Software reviews", "Tech tutorials"],
                "goals": ["Monetization growth", "Brand authority", "Course launch"]
            },
            "current_trends": [
                {
                    "name": "AI Tools Reviews",
                    "relevance": 98,
                    "competition": "Very High",
                    "opportunity": "Niche AI focus areas"
                },
                {
                    "name": "Budget Tech Finds",
                    "relevance": 89,
                    "competition": "Medium",
                    "opportunity": "Value-focused content"
                },
                {
                    "name": "Tech Sustainability",
                    "relevance": 74,
                    "competition": "Low",
                    "opportunity": "Repair and longevity content"
                },
                {
                    "name": "Smart Home DIY",
                    "relevance": 83,
                    "competition": "Medium",
                    "opportunity": "Tutorial series potential"
                }
            ],
            "predictions": [
                {
                    "trend": "AR/VR Consumer Products",
                    "timeline": "2 months",
                    "confidence": 91,
                    "action": "Build expertise, create primer content"
                },
                {
                    "trend": "Personal Data Security",
                    "timeline": "1 month",
                    "confidence": 86,
                    "action": "Privacy-focused review series"
                }
            ],
            "content_calendar": [
                {
                    "date": "Today",
                    "content": "Top 5 AI Tools for Creators",
                    "format": "YouTube video",
                    "trend_alignment": ["AI Tools", "Creator Economy"]
                },
                {
                    "date": "In 3 days",
                    "content": "Budget Laptop Showdown 2024",
                    "format": "Comparison video",
                    "trend_alignment": ["Budget Tech", "Student Season"]
                },
                {
                    "date": "Next week",
                    "content": "Make Your Home Smarter for Under $100",
                    "format": "Tutorial series",
                    "trend_alignment": ["Smart Home DIY", "Budget Tech"]
                }
            ],
            "roi_analysis": {
                "current_strategy": {
                    "investment": "$3000/month",
                    "time": "50 hours/week",
                    "return": "4.5x",
                    "growth_rate": "10%/month"
                },
                "optimized_strategy": {
                    "investment": "$3000/month",
                    "time": "45 hours/week",
                    "return": "6.2x",
                    "growth_rate": "18%/month",
                    "changes": [
                        "Shorts/TikTok expansion",
                        "Affiliate optimization",
                        "Course pre-launch content"
                    ]
                }
            },
            "competitive_insights": {
                "main_competitors": 25,
                "market_position": "Established Authority",
                "differentiators": [
                    "In-depth technical analysis",
                    "Honest, unbiased reviews",
                    "Strong community trust"
                ],
                "threats": [
                    "Saturation in AI reviews",
                    "Big tech channel competition",
                    "Review unit access"
                ],
                "opportunities": [
                    "AR/VR first-mover advantage",
                    "Security/privacy niche",
                    "B2B consultation services"
                ]
            }
        }
    
    def _create_fitness_coach_scenario(self) -> Dict[str, Any]:
        """Create a fitness coach scenario."""
        return {
            "persona": {
                "name": "FitLife Coach Mike",
                "type": "Online Fitness Coach",
                "followers": 75000,
                "platform": "Instagram, TikTok, App",
                "expertise": ["HIIT workouts", "Nutrition", "Mental wellness"],
                "goals": ["App launch", "Online coaching scale", "Book deal"]
            },
            "current_trends": [
                {
                    "name": "Micro-Workouts",
                    "relevance": 93,
                    "competition": "Low",
                    "opportunity": "5-minute routine series"
                },
                {
                    "name": "Mind-Body Connection",
                    "relevance": 86,
                    "competition": "Medium",
                    "opportunity": "Holistic fitness approach"
                },
                {
                    "name": "Home Gym Setups",
                    "relevance": 81,
                    "competition": "High",
                    "opportunity": "Budget setup guides"
                },
                {
                    "name": "Recovery and Rest",
                    "relevance": 77,
                    "competition": "Low",
                    "opportunity": "Recovery protocol content"
                }
            ],
            "predictions": [
                {
                    "trend": "Wearable Fitness Gaming",
                    "timeline": "3 months",
                    "confidence": 82,
                    "action": "Gamification integration planning"
                },
                {
                    "trend": "Corporate Wellness Programs",
                    "timeline": "2 months",
                    "confidence": 89,
                    "action": "B2B content development"
                }
            ],
            "content_calendar": [
                {
                    "date": "Tomorrow",
                    "content": "5-Minute Morning Energy Boost",
                    "format": "Instagram Reel",
                    "trend_alignment": ["Micro-Workouts", "Morning Routines"]
                },
                {
                    "date": "This weekend",
                    "content": "Mind-Body Reset Challenge",
                    "format": "Live session",
                    "trend_alignment": ["Mind-Body Connection", "Community"]
                },
                {
                    "date": "Next week",
                    "content": "Recovery Week Protocol",
                    "format": "Email series + videos",
                    "trend_alignment": ["Recovery and Rest", "Education"]
                }
            ],
            "roi_analysis": {
                "current_strategy": {
                    "investment": "$800/month",
                    "time": "35 hours/week",
                    "return": "3.8x",
                    "growth_rate": "15%/month"
                },
                "optimized_strategy": {
                    "investment": "$800/month",
                    "time": "30 hours/week",
                    "return": "5.5x",
                    "growth_rate": "25%/month",
                    "changes": [
                        "App pre-launch campaign",
                        "Corporate wellness pivot",
                        "Micro-content strategy"
                    ]
                }
            },
            "competitive_insights": {
                "main_competitors": 18,
                "market_position": "Growing Influencer",
                "differentiators": [
                    "Science-based approach",
                    "Inclusive fitness philosophy",
                    "Strong transformation stories"
                ],
                "threats": [
                    "Celebrity trainer competition",
                    "Free content saturation",
                    "Platform algorithm changes"
                ],
                "opportunities": [
                    "Corporate wellness gap",
                    "Micro-workout leadership",
                    "Recovery specialization"
                ]
            }
        }
    
    def _create_small_business_scenario(self) -> Dict[str, Any]:
        """Create a small business scenario."""
        return {
            "persona": {
                "name": "Artisan Crafts Co.",
                "type": "Handmade Goods Business",
                "followers": 12000,
                "platform": "Instagram, Etsy, TikTok",
                "expertise": ["Handmade jewelry", "Custom gifts", "Sustainable crafts"],
                "goals": ["Scale production", "Retail partnerships", "Workshop expansion"]
            },
            "current_trends": [
                {
                    "name": "Personalized Gifts",
                    "relevance": 96,
                    "competition": "Medium",
                    "opportunity": "Custom jewelry line"
                },
                {
                    "name": "Process Videos",
                    "relevance": 91,
                    "competition": "Low",
                    "opportunity": "Behind-the-scenes content"
                },
                {
                    "name": "Sustainable Packaging",
                    "relevance": 84,
                    "competition": "Low",
                    "opportunity": "Eco-friendly branding"
                },
                {
                    "name": "Local Artisan Movement",
                    "relevance": 88,
                    "competition": "Medium",
                    "opportunity": "Community partnerships"
                }
            ],
            "predictions": [
                {
                    "trend": "Live Shopping Events",
                    "timeline": "1 month",
                    "confidence": 90,
                    "action": "Plan first live sale event"
                },
                {
                    "trend": "Craft Subscription Boxes",
                    "timeline": "2 months",
                    "confidence": 83,
                    "action": "Develop subscription model"
                }
            ],
            "content_calendar": [
                {
                    "date": "Today",
                    "content": "Making Your Custom Order - Timelapse",
                    "format": "TikTok/Reel",
                    "trend_alignment": ["Process Videos", "Personalization"]
                },
                {
                    "date": "This week",
                    "content": "Sustainable Packaging Reveal",
                    "format": "Instagram post series",
                    "trend_alignment": ["Sustainable Packaging", "Brand Values"]
                },
                {
                    "date": "Next week",
                    "content": "Local Artisan Collaboration",
                    "format": "Joint live stream",
                    "trend_alignment": ["Local Artisan Movement", "Community"]
                }
            ],
            "roi_analysis": {
                "current_strategy": {
                    "investment": "$300/month",
                    "time": "25 hours/week",
                    "return": "2.5x",
                    "growth_rate": "20%/month"
                },
                "optimized_strategy": {
                    "investment": "$300/month",
                    "time": "20 hours/week",
                    "return": "4.1x",
                    "growth_rate": "35%/month",
                    "changes": [
                        "Process content focus",
                        "Live shopping adoption",
                        "Subscription model test"
                    ]
                }
            },
            "competitive_insights": {
                "main_competitors": 8,
                "market_position": "Niche Leader",
                "differentiators": [
                    "Unique artistic style",
                    "Personal customer service",
                    "Local community focus"
                ],
                "threats": [
                    "Mass-produced competition",
                    "Material cost increases",
                    "Time scalability limits"
                ],
                "opportunities": [
                    "Live shopping untapped",
                    "Workshop revenue stream",
                    "B2B corporate gifts"
                ]
            }
        }
    
    def get_scenario(self, scenario_name: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific scenario by name.
        
        Args:
            scenario_name: Name of the scenario to retrieve
            
        Returns:
            Scenario data or None if not found
        """
        return self.scenarios.get(scenario_name)
    
    def list_scenarios(self) -> List[str]:
        """
        Get list of available scenario names.
        
        Returns:
            List of scenario names
        """
        return list(self.scenarios.keys())
    
    def get_scenario_summary(self, scenario_name: str) -> Optional[Dict[str, str]]:
        """
        Get a summary of a scenario.
        
        Args:
            scenario_name: Name of the scenario
            
        Returns:
            Summary dict with key information
        """
        scenario = self.get_scenario(scenario_name)
        if not scenario:
            return None
        
        persona = scenario.get('persona', {})
        return {
            'name': persona.get('name', 'Unknown'),
            'type': persona.get('type', 'Unknown'),
            'followers': persona.get('followers', 0),
            'main_goal': persona.get('goals', [''])[0] if persona.get('goals') else '',
            'top_trend': scenario.get('current_trends', [{}])[0].get('name', 'None'),
            'roi_improvement': f"{scenario.get('roi_analysis', {}).get('optimized_strategy', {}).get('return', 0)}x"
        }
    
    def generate_custom_scenario(
        self,
        business_type: str,
        followers: int,
        platform: str,
        goals: List[str]
    ) -> Dict[str, Any]:
        """
        Generate a custom scenario based on inputs.
        
        Args:
            business_type: Type of business/creator
            followers: Current follower count
            platform: Primary platform
            goals: List of business goals
            
        Returns:
            Custom scenario dict
        """
        # Generate trends based on business type
        trend_pool = [
            "AI Integration", "Sustainability", "Personalization",
            "Live Content", "Short-form Video", "Community Building",
            "Educational Content", "Behind-the-scenes", "User-generated Content",
            "Micro-niches", "Cross-platform Strategy", "Authenticity"
        ]
        
        selected_trends = random.sample(trend_pool, 4)
        
        return {
            "persona": {
                "name": f"Custom {business_type}",
                "type": business_type,
                "followers": followers,
                "platform": platform,
                "goals": goals
            },
            "current_trends": [
                {
                    "name": trend,
                    "relevance": random.randint(70, 95),
                    "competition": random.choice(["Low", "Medium", "High"]),
                    "opportunity": f"Leverage {trend.lower()} for growth"
                }
                for trend in selected_trends
            ],
            "predictions": [
                {
                    "trend": f"Emerging {random.choice(trend_pool)}",
                    "timeline": f"{random.randint(1, 4)} weeks",
                    "confidence": random.randint(75, 90),
                    "action": "Start preparing content"
                }
                for _ in range(2)
            ],
            "roi_analysis": {
                "current_strategy": {
                    "return": f"{random.uniform(2, 4):.1f}x",
                    "growth_rate": f"{random.randint(5, 15)}%/month"
                },
                "optimized_strategy": {
                    "return": f"{random.uniform(3, 6):.1f}x",
                    "growth_rate": f"{random.randint(15, 30)}%/month"
                }
            }
        }
    
    def export_scenario(self, scenario_name: str, format: str = 'json') -> str:
        """
        Export a scenario in specified format.
        
        Args:
            scenario_name: Name of scenario to export
            format: Export format ('json', 'markdown')
            
        Returns:
            Formatted scenario data
        """
        scenario = self.get_scenario(scenario_name)
        if not scenario:
            return ""
        
        if format == 'json':
            return json.dumps(scenario, indent=2, default=str)
        
        elif format == 'markdown':
            persona = scenario.get('persona', {})
            md = f"# Marketing Intelligence Report: {persona.get('name', 'Unknown')}\n\n"
            md += f"**Type:** {persona.get('type', 'Unknown')}\n"
            md += f"**Followers:** {persona.get('followers', 0):,}\n"
            md += f"**Platform:** {persona.get('platform', 'Unknown')}\n\n"
            
            md += "## Current Trends\n\n"
            for trend in scenario.get('current_trends', []):
                md += f"- **{trend['name']}** (Relevance: {trend['relevance']}%)\n"
                md += f"  - Competition: {trend['competition']}\n"
                md += f"  - Opportunity: {trend['opportunity']}\n\n"
            
            md += "## Predictions\n\n"
            for pred in scenario.get('predictions', []):
                md += f"- **{pred['trend']}**\n"
                md += f"  - Timeline: {pred['timeline']}\n"
                md += f"  - Confidence: {pred['confidence']}%\n"
                md += f"  - Action: {pred['action']}\n\n"
            
            roi = scenario.get('roi_analysis', {})
            md += "## ROI Analysis\n\n"
            md += f"- Current ROI: {roi.get('current_strategy', {}).get('return', 'N/A')}\n"
            md += f"- Optimized ROI: {roi.get('optimized_strategy', {}).get('return', 'N/A')}\n"
            
            return md
        
        return ""


# Convenience functions
def load_demo_scenario(scenario_name: str) -> Optional[Dict[str, Any]]:
    """Quick function to load a demo scenario."""
    scenarios = DemoScenarios()
    return scenarios.get_scenario(scenario_name)


def list_available_scenarios() -> List[str]:
    """Get list of available demo scenarios."""
    scenarios = DemoScenarios()
    return scenarios.list_scenarios()


def create_custom_scenario(**kwargs) -> Dict[str, Any]:
    """Create a custom scenario with provided parameters."""
    scenarios = DemoScenarios()
    return scenarios.generate_custom_scenario(**kwargs)