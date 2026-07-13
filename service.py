from sqlalchemy.orm import Session
from fastapi import HTTPException
from model import EmployeeModel
from schemas import EmployeeResponseDTO, EmployeeUpdate

def get_all_employee(db : Session):
    return db.query(EmployeeModel).all()

def find_employee(db : Session, department : str):
    result = db.query(EmployeeModel).filter(EmployeeModel.department.like(f"%{department}%")).all()
    if not result:
        raise HTTPException(status_code=404,detail="Không tìm thấy nhân viên")
    return result

def get_id_employee(db : Session,employee_id : int):
    result = db.query(EmployeeModel).filter(
        EmployeeModel.id == employee_id
    ).first()
    if not result:
        raise HTTPException (status_code=404,detail="Không có trong danh sách")
    return result

def add_employee(db : Session, add : EmployeeResponseDTO):
    try:
        new_employee = EmployeeModel(
            full_name = add.full_name,
            department = add.department,
            position = add.position,
            salary = add.salary
        )
        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)
        return new_employee
    except Exception:
        db.rollback()
        raise HTTPException(status_code=400,detail="Thêm thất bại")

def update_to_employee(db : Session,employee_id : int ,up: EmployeeUpdate):
    up_employee = get_id_employee(db,employee_id)
    
    up_employee.full_name = up.full_name
    up_employee.department = up.department
    up_employee.position = up.position
    up_employee.salary = up.salary

    db.commit()
    db.refresh(up_employee)
    return up_employee

def remove_employee(db : Session, employee_id : int):
    delete_employee = get_id_employee(db,employee_id)

    db.delete(delete_employee)
    db.commit()
    return delete_employee