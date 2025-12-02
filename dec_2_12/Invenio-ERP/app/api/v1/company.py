from fastapi import APIRouter, Depends, HTTPException
from app.api.deps import get_tenant_session
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
from app.db.models.auth import User

router = APIRouter()

@router.get("/")
def create_company(db: Session = Depends(get_tenant_session)):
    try:
        db_users = db.query(User).all()
        print(db_users)
        return {"message": "Company created successfully"}
    except OperationalError as error:
        raise HTTPException(status_code=500, detail=error._message())

    
    
