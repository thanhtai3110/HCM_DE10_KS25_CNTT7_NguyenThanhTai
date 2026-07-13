from typing import Any 
from pydantic import BaseModel
def APIResponse(
        status_code : int,
        error : Any,
        message : str,
        data : Any
):
    return {
        "status_code": status_code,
        "error": error,
        "message": message,
        "data" : data
    }

class EmployeeResponseDTO(BaseModel):
    full_name : str 
    department : str
    position : str 
    salary : float

class EmployeeUpdate(BaseModel):
    full_name : str 
    department : str
    position : str 
    salary : float