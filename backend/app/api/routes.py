
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.workflow import WorkflowRequest, ApprovalRequest, WorkflowResponse
from app.services import workflow_service
from app.core.database import get_db
from app.schemas.requirement import (
    RequirementCreate,
    RequirementUpdate,
    RequirementResponse
)
from app.services import requirement_service

router = APIRouter()


@router.get("/")
def root():
    return {
        "message": "AI Engineering Assistant API is running!"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# CREATE
@router.post(
    "/requirements",
    response_model=RequirementResponse,
    status_code=status.HTTP_201_CREATED
)
def create_requirement(
    data: RequirementCreate,
    db: Session = Depends(get_db)
):
    return requirement_service.create_requirement(db, data)


# READ ALL
@router.get(
    "/requirements",
    response_model=list[RequirementResponse]
)
def get_requirements(db: Session = Depends(get_db)):
    return requirement_service.get_all_requirements(db)


# READ ONE
@router.get(
    "/requirements/{requirement_id}",
    response_model=RequirementResponse
)
def get_requirement(
    requirement_id: int,
    db: Session = Depends(get_db)
):
    requirement = requirement_service.get_requirement(
        db, requirement_id
    )

    if requirement is None:
        raise HTTPException(
            status_code=404,
            detail="Requirement not found"
        )

    return requirement


# UPDATE
@router.put(
    "/requirements/{requirement_id}",
    response_model=RequirementResponse
)
def update_requirement(
    requirement_id: int,
    data: RequirementUpdate,
    db: Session = Depends(get_db)
):
    requirement = requirement_service.get_requirement(
        db, requirement_id
    )

    if requirement is None:
        raise HTTPException(
            status_code=404,
            detail="Requirement not found"
        )

    return requirement_service.update_requirement(
        db, requirement, data
    )


# DELETE
@router.delete("/requirements/{requirement_id}")
def delete_requirement(
    requirement_id: int,
    db: Session = Depends(get_db)
):
    requirement = requirement_service.get_requirement(
        db, requirement_id
    )

    if requirement is None:
        raise HTTPException(
            status_code=404,
            detail="Requirement not found"
        )

    requirement_service.delete_requirement(db, requirement)

    return {
        "message": "Requirement deleted successfully"
    }


# ---------------- WORKFLOW ROUTES ----------------

@router.post("/workflows", response_model=WorkflowResponse)
def create_workflow(data: WorkflowRequest):
    return workflow_service.start_workflow(data.user_request)


@router.get("/workflows/{thread_id}", response_model=WorkflowResponse)
def get_workflow(thread_id: str):
    result = workflow_service.get_workflow_status(thread_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found."
        )

    return result


@router.post(
    "/workflows/{thread_id}/decision",
    response_model=WorkflowResponse
)
def submit_workflow_decision(
    thread_id: str,
    data: ApprovalRequest
):
    current_status = workflow_service.get_workflow_status(thread_id)

    if current_status is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found."
        )

    if current_status["status"] != "pending_approval":
        raise HTTPException(
            status_code=409,
            detail="This workflow is not waiting for approval."
        )

    try:
        return workflow_service.submit_approval(
            thread_id,
            data.decision
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )