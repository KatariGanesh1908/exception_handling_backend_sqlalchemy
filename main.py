
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from database import get_db, engine, Base
from models import Student

app = FastAPI()


@app.post("/students")
def add_student(db: Session = Depends(get_db)):

    try:
        # 1. Try to insert student
        student = Student(
            student_name="Gani",
            age=20,
            city="Chittoor"
        )

        db.add(student)
        db.commit()

    except SQLAlchemyError:
        # 2. Handle database error
        db.rollback()
        return {"error": "Database error occurred"}

    else:
        # 3. Runs when no error occurs
        return {"message": "Student added successfully"}

    finally:
        # 4. Always executes
        print("Database operation completed")

@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    try:
        # 1. Search student in database
        student = db.query(Student).filter(
            Student.student_id == student_id
        ).first()

        # Check whether student exists
        if student is None:
            raise ValueError("Student not found")

    except SQLAlchemyError:
        # 2. Handle database error
        db.rollback()
        return {"error": "Database error occurred"}

    except ValueError as e:
        return {"error": str(e)}

    else:
        # 3. Runs when no error occurs
        return {
            "student_id": student.student_id,
            "student_name": student.student_name,
            "age": student.age,
            "city": student.city
        }

    finally:
        # 4. Always executes
        print("Student retrieval completed")

@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    try:
        student = db.query(Student).filter(
            Student.student_id == student_id
        ).first()

        if student is None:
            raise ValueError("Student not found")

        db.delete(student)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        return {"error": "Database error occurred"}

    except ValueError as e:
        return {"error": str(e)}

    else:
        return {"message": "Student deleted successfully"}

    finally:
        print("Delete operation completed")
