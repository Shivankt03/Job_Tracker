from fastapi import FastAPI,HTTPException,Depends
from app.schemas import ApplicationCreate,ApplicationUpdate,ApplicationResponse
from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import *




app = FastAPI(title="JobTrack API")

# applications = []

# next_id = 1
# students = [{"id": 1, "name": "Rahul", "course": "BCA"},
#     {"id": 2, "name": "Aman", "course": "B.Tech"},
#     {"id": 3, "name": "Priya", "course": "MCA"}
#     ]
# jobs = [
#     {"id": 1, "title": "Python Developer", "company": "TCS"},
#     {"id": 2, "title": "Backend Developer", "company": "Infosys"},
#     {"id": 3, "title": "Web Developer", "company": "Wipro"}
# ]

# @app.get("/")
# def home():
#     return{"message": "Welcome to jobTrack API"}

# @app.get("/about")
# def about():
#     return{
#         "project": "JobTrack",
#         "description":"job Application Management API"
        
#     }
# @app.get("/students")
# def student():
#     return students
        
# @app.get("/students/{student_id}")
# def student_id(student_id: int):
#     for student in students:
#         if student['id'] == student_id:
#             return student
#     return {"message":"Student not found"}

# @app.get("/jobs")
# def get_jobs():
#     return jobs

# @app.post("/applications", status_code=201)
# def create_application(data: ApplicationCreate):
#     global next_id
    
#     new_application = {
#         "id": next_id,
#         **data.model_dump()
        
#     }
#     applications.append(new_application)
#     next_id +=1
    
#     return{
#         "message": "Application created successfully",
#         "data": new_application
#     }
    
# @app.get("/applications/search")
# def get_byCompany_name(company:str):
#     result = []
#     for application in applications:
#         if application["company"].lower() == company.lower():
#             result.append(application)
    
#     return result

# @app.get("/application/status&company")
# def get_by_status(company: Optional[str],status: Optional[str] = None):
    
#     if status is None:
#         return applications
    
#     result = []
    
#     for application in applications:
#         if application["status"].lower() == status.lower():
#             result.append(application)
#     return result
            

# @app.get("/applications")
# def get_applications():
#     return applications

# @app.get("/applications/{application_id}")
# def get_application(application_id: int):
    
#     for application in applications:
#         if application["id"] == application_id:
#             return application
    
#     raise HTTPException(
#         status_code=404,
#         detail="Application not found"
#     )

# @app.put("/applications/{application_id}")
# def update_application(application_id:int,data:ApplicationUpdate):
#     for application in applications:
#         if application["id"] == application_id:
#             application.update(data.model_dump())
#             return{
#                 "message" : "Application updated successfully",
#                 "data" : application
#             }
    
#     raise HTTPException(
#         status_code=404,
#         detail="Application not found"
#     )

# @app.delete("/applications/{application_id}")
# def delete_application(application_id: int):
#     for index, application in enumerate(applications):
#         if application["id"] == application_id:
#             deleted = applications.pop(index)
            
#             return{
#                 "message": "Application deleted successfully",
#                 "data": deleted
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="Application not found"
#     )

from app.database import Base
Base.metadata.create_all(bind=engine)

@app.post("/applications",status_code=201,response_model=ApplicationResponse)
def create_application(data:ApplicationCreate,db:Session = Depends(get_db)):
    new_application = Application(**data.model_dump())
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    
    return new_application

@app.get('/applications',response_model=list[ApplicationResponse])
def get(db: Session = Depends(get_db)):
    
    applications = db.query(Application).all()
    return applications

    
@app.get("/applications/{application_id}",response_model=ApplicationResponse)
def get_application(application_id:int,db:Session=Depends(get_db)):
    application = db.get(Application,application_id)
    
    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )
    return application
    


@app.get("/application/search",response_model=list[ApplicationResponse])
def search_applications(company:str |None = None,status:str |None = None,db:Session = Depends(get_db)):
    query = db.query(Application)
    if company:
        query = query.filter(
        Application.company.ilike(f"%{company}%")
    )
    if status:
        query = query.filter(
            Application.status.ilike(status)
        )
    return query.all()

@app.put("/applications/{application_id}",response_model=ApplicationResponse)
def update_appliction(
    application_id: int,
    data: ApplicationUpdate,
    db:Session = Depends(get_db)
):
    application = db.get(Application,application_id)
    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )
        
    for key,value in data.model_dump().items():
        setattr(application, key, value)
    
    db.commit()
    db.refresh(application)
    
    return application


# @app.post("/test/create-user-with-applications")
# def create_test_data(db: Session = Depends(get_db)):

#     user = User(
#         name="Rahul",
#         email="rahul@gmail.com"
#     )

#     application1 = Application(
#         company="Google",
#         role="Python Developer",
#         status="Applied",
#         salary=600000
#     )

#     application2 = Application(
#         company="Amazon",
#         role="Backend Developer",
#         status="Interview",
#         salary=800000
#     )

#     user.applications.append(application1)
#     user.applications.append(application2)

#     db.add(user)
#     db.commit()
#     db.refresh(user)

#     return {
#         "message": "User and applications created",
#         "user_id": user.id,
#         "applications": [
#             application.company for application in user.applications
#         ]
#     }
    
    
# @app.get("/test/users/{user_id}")
# def test_user_relationship(user_id:int,db:Session=Depends(get_db)):
#     user = db.query(User).filter(User.id == user_id).first()
    
#     if not user:
#         raise HTTPException(404,"User not found")
    
#     return{
#         "name": user.name,
#         "applications":[
#             {
#                 "company": app.company,
#                 "role": app.role
#             }
#             for app in user.applications
#         ]
#     }

@app.delete("/applications/{application_id}")
def delete_application(
    application_id: int,
    db: Session = Depends(get_db)
):

    application = crud.get_application(db, application_id)

    if not application:
        raise HTTPException(404, "Application not found")

    crud.delete_application(db, application)

    return {"message": "Application deleted successfully"}