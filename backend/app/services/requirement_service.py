
from sqlalchemy.orm import Session

from app.models.requirement import Requirement
from app.schemas.requirement import RequirementCreate, RequirementUpdate


def create_requirement(db: Session, data: RequirementCreate):
    requirement = Requirement(**data.model_dump())

    db.add(requirement)
    db.commit()
    db.refresh(requirement)

    return requirement


def get_all_requirements(db: Session):
    return db.query(Requirement).all()


def get_requirement(db: Session, requirement_id: int):
    return db.query(Requirement).filter(
        Requirement.id == requirement_id
    ).first()


def update_requirement(
    db: Session,
    requirement: Requirement,
    data: RequirementUpdate
):
    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(requirement, key, value)

    db.commit()
    db.refresh(requirement)

    return requirement


def delete_requirement(db: Session, requirement: Requirement):
    db.delete(requirement)
    db.commit()
