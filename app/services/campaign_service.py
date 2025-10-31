# app/services/campaign_service.py
from app.models.campaign_model import CampaignBrief

def generate_campaign_assets(campaign: CampaignBrief):
    """
    Mock generator that simulates OpenAI output for demo purposes.
    No external API calls are made.
    """
    ad_copy_variations = [
        f"Stay cool with {campaign.product_name}! Perfect for {campaign.target_audience}.",
        f"Make every splash count with {campaign.product_name} — {campaign.tone} and refreshing!",
        f"{campaign.product_name}: {campaign.goals} made easy and fun!",
    ]

    image_prompts = [
        f"high-energy scene of {campaign.target_audience} enjoying {campaign.product_name}, vibrant summer tones",
        f"macro shot of chilled {campaign.product_name} bottle with water drops, sunny outdoor background",
        f"friends laughing and clinking {campaign.product_name} bottles under bright sunlight, fun vibe",
    ]

    coherence_scores = [0.93, 0.88, 0.90]

    ab_test_recommendation = (
        "Try Ad Copy #1 with Image #3 for social media engagement. "
        "Ad Copy #2 with Image #1 may perform better for paid ads."
    )

    return {
        "ad_copy_variations": ad_copy_variations,
        "image_prompts": image_prompts,
        "coherence_scores": coherence_scores,
        "ab_test_recommendation": ab_test_recommendation,
    }
