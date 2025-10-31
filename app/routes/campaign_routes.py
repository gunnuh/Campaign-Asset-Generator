from fastapi import APIRouter, HTTPException
from app.models.campaign_model import CampaignBrief
from app.services import campaign_service  # ✅ singular file now
import traceback

router = APIRouter()

@router.post("/generate")
async def generate_campaign_assets(brief: CampaignBrief):
    try:
        # ✅ Use the mock generator directly
        result = campaign_service.generate_campaign_assets(brief)

        # ✅ Combine and return clean result
        return {
            "campaign_name": brief.campaign_name,
            **result
        }

    except Exception as e:
        print("❌ ERROR in /generate route:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
