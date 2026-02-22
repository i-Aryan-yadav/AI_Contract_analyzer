from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.contract_service import ContractService

router = APIRouter()

@router.post("/upload")
async def upload_contract(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    service = ContractService(db)
    try:
        contract = await service.process_contract(file)
        return {"contract_id": contract.id, "message": "Contract processed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{contract_id}")
async def get_contract(contract_id: str, db: AsyncSession = Depends(get_db)):
    service = ContractService(db)
    contract = await service.get_contract(contract_id)
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
    
    return contract
