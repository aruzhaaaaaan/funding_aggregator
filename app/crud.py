from sqlalchemy.orm import Session
from app import models, schemas
from app.core.security import get_password_hash, verify_password


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == int(user_id)).first()


### Grants CRUD
def create_grant(db: Session, grant_in: schemas.GrantCreate):
    db_grant = models.Grant(
        title=grant_in.title,
        description=grant_in.description,
        organization=grant_in.organization,
        amount_min=grant_in.amount_min,
        amount_max=grant_in.amount_max,
        currency=grant_in.currency,
        deadline=grant_in.deadline,
        url=grant_in.url,
        tags=grant_in.tags,
    )
    db.add(db_grant)
    db.commit()
    db.refresh(db_grant)
    return db_grant


def get_grant(db: Session, grant_id: int):
    return db.query(models.Grant).filter(models.Grant.id == int(grant_id)).first()


def list_grants(db: Session, q: str | None = None, skip: int = 0, limit: int = 20):
    query = db.query(models.Grant)
    if q:
        like = f"%{q}%"
        query = query.filter((models.Grant.title.ilike(like)) | (models.Grant.organization.ilike(like)))
    return query.order_by(models.Grant.created_at.desc()).offset(skip).limit(limit).all()


def update_grant(db: Session, grant: models.Grant, patch: schemas.GrantUpdate):
    for field, value in patch.dict(exclude_unset=True).items():
        setattr(grant, field, value)
    db.add(grant)
    db.commit()
    db.refresh(grant)
    return grant


def delete_grant(db: Session, grant: models.Grant):
    db.delete(grant)
    db.commit()
    return True
