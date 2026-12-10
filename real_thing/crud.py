from sqlalchemy.orm import Session

import models
import schemas


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(**employee.model_dump())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)  # loads the auto-generated EmployeeID
    return db_employee


def get_employees(db: Session):
    return db.query(models.Employee).all()


def get_employee(db: Session, employee_id: int):
    return (
        db.query(models.Employee)
        .filter(models.Employee.EmployeeID == employee_id)
        .first()
    )


def get_employee_by_email(db: Session, email: str):
    return db.query(models.Employee).filter(models.Employee.Email == email).first()


def update_employee(db: Session, employee_id: int, employee: schemas.EmployeeCreate):
    db_employee = get_employee(db, employee_id)
    if db_employee is None:
        return None

    for key, value in employee.model_dump().items():
        setattr(db_employee, key, value)

    db.commit()
    db.refresh(db_employee)
    return db_employee


def delete_employee(db: Session, employee_id: int):
    db_employee = get_employee(db, employee_id)
    if db_employee is None:
        return None

    db.delete(db_employee)
    db.commit()
    return db_employee