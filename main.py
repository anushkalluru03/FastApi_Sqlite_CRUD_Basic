from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel
import models
from database import engine,sessionLocal
from sqlalchemy.orm import Session


app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    try:
        db = sessionLocal()
        yield db
    finally:
        db.close()

class Book(BaseModel):
    title : str


@app.get("/")
def get_books(db : Session = Depends(get_db)):
    return db.query(models.Books).all()

@app.post("/addbook")
def add_book(bookname:Book,db : Session = Depends(get_db)):
    book_model = models.Books()
    book_model.name = bookname.title
    db.add(book_model)
    db.commit()
    return {"message":f"add book {bookname.title}","books":db.query(models.Books).all()}



@app.put("/update/{book_id}")
def update_book(book_id : int,bookname : Book,db : Session = Depends(get_db)):
    book_model = db.query(models.Books).filter(models.Books.id == book_id).first()
    if book_model is None:
        raise HTTPException(detail="No Book with that id found",status_code=404)
    book_model.name = bookname.title
    db.add(book_model)
    db.commit()
    return {"message":f"update book at index {book_id}","books": db.query(models.Books).all()}



@app.delete("/delete/{book_id}")
def del_book(book_id:int,db : Session = Depends(get_db)):
    book_model = db.query(models.Books).filter(models.Books.id == book_id).first()
    if book_model is None:
        raise HTTPException(detail="No Book with that id found",status_code=404)
    db.query(models.Books).filter(models.Books.id == book_id).delete()
    db.commit()
    return {"message":f"Deleted book with id {book_id}","books":db.query(models.Books).all()}
    

