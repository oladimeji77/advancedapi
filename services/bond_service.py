from sqlalchemy.orm import Session
from app.models.bond import Bond
from app.schemas.bond import BondCreate

def create_bond(db: Session, bond: BondCreate):
    db_bond = Bond(**bond.dict())
    db.add(db_bond)
    db.commit()
    db.refresh(db_bond)
    return db_bond

def get_all_bonds(db: Session):
    return db.query(Bond).all()
