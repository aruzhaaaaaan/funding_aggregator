from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from sqlalchemy.orm import Session
from app.db.session import get_db
from app import crud, schemas
from app.api.auth import get_current_user
from app.utils import ensure_admin

router = APIRouter(prefix="/grants", tags=["grants"])


@router.post("/", response_model=schemas.GrantRead, status_code=status.HTTP_201_CREATED)
def create_grant(grant_in: schemas.GrantCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    ensure_admin(current_user)
    return crud.create_grant(db, grant_in)


@router.get("/", response_model=List[schemas.GrantRead])
def read_grants(q: str | None = Query(None), skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return crud.list_grants(db, q=q, skip=skip, limit=limit)


@router.get("/{grant_id}", response_model=schemas.GrantRead)
def read_grant(grant_id: int, db: Session = Depends(get_db)):
    grant = crud.get_grant(db, grant_id)
    if not grant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grant not found")
    return grant


@router.put("/{grant_id}", response_model=schemas.GrantRead)
def update_grant(grant_id: int, patch: schemas.GrantUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    ensure_admin(current_user)
    grant = crud.get_grant(db, grant_id)
    if not grant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grant not found")
    return crud.update_grant(db, grant, patch)


@router.delete("/{grant_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_grant(grant_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    ensure_admin(current_user)
    grant = crud.get_grant(db, grant_id)
    if not grant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grant not found")
    crud.delete_grant(db, grant)
    return None
