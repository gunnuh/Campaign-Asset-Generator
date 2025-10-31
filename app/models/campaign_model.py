from pydantic import BaseModel

class CampaignBrief(BaseModel):
    campaign_name: str
    product_name: str
    target_audience: str
    tone: str
    goals: str
