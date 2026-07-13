from fastapi import FastAPI,Depends,HTTPException,status
from database import engine,get_db,Base
from sqlalchemy import text
from sqlalchemy.orm import Session
from model import *
from schemas import *
from service import get_all_employee,find_employee,get_id_employee,add_employee,update_to_employee,remove_employee
app = FastAPI(
    title="Manager Company"
)

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_root(db : Session=Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
            "message":"API đang chạy"
        }

@app.get("/employees",status_code=status.HTTP_200_OK)
def show_all_employee(db : Session= Depends(get_db)):
    return APIResponse(
        200,None,"Lấy thành công danh sách",get_all_employee(db)
    )

@app.get("/employees/department",status_code=status.HTTP_200_OK)
def search_employee(department : str , db : Session=Depends(get_db)):
    return APIResponse(
        200,None,"Đã tìm thấy",find_employee(db,department)
    )

@app.get("/employees{employee_id}",status_code=status.HTTP_200_OK)
def show_id_employee(employee_id : int,db : Session= Depends(get_db)):
    return APIResponse(
        200,None,"Lấy thành công",get_id_employee(db,employee_id)
    )

@app.post("/employees",status_code=status.HTTP_201_CREATED)
def create_employee(add : EmployeeResponseDTO,db : Session=Depends(get_db)):
    return APIResponse(
        201,None,"Thêm thành công",add_employee(db,add)
    )

@app.put("/employees/{employee_id}",status_code=status.HTTP_200_OK)
def update_employee(employee_id : int ,up: EmployeeUpdate,db : Session=Depends(get_db)):
    return APIResponse(
        200,None,"Cập nhật thành công",update_to_employee(db,employee_id,up)
    )

@app.delete("/employees/{employee_id}",status_code=status.HTTP_200_OK)
def delete_employee(employee_id : int, db: Session=Depends(get_db)):
    return APIResponse(
        200,None,"Xóa thành công",remove_employee(db,employee_id)
    )