# app/services/image_gen.py
import os

def generate_image_prompts(brief, ad_copies):
    """
    Mock image prompt generator for local testing.
    Generates 3 creative image descriptions based on campaign brief.
    """
    print("🧪 Using mock image prompt generator")
    return [
        f"Vibrant scene showing {brief.target_audience} enjoying {brief.product_name}, summer vibes.",
        f"Close-up product shot of {brief.product_name} highlighting freshness and energy.",
        f"Group of friends having fun with {brief.product_name}, expressing {brief.tone.lower()} spirit."
    ]
