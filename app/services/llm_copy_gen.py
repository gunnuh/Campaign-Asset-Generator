# app/services/llm_copy_gen.py
import os

def generate_ad_copies(brief):
    """
    Mock ad copy generator for local/offline testing.
    Simulates AI output without using external APIs.
    """
    print("🧪 Using mock ad copy generator")
    return [
        f"Stay cool with {brief.product_name}! Perfect for {brief.target_audience}.",
        f"Make every moment {brief.tone.lower()} with {brief.product_name}.",
        f"{brief.product_name}: {brief.goals.capitalize()} made simple!"
    ]

