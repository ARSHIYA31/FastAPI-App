from fastapi import FastAPI
from . import models
from .database import engine
from .routers import blog, user, authentication

app = FastAPI()

models.Base.metadata.create_all(engine)


app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)






# @app.post('/blog', status_code=status.HTTP_201_CREATED,tags=['blogs']) #it can also be given directed as status_code = 201
# def create(request: schemas.Blog, db : Session = Depends(get_db) ):
#     new_blog = models.Blog(title=request.title,body=request.body,user_id=1)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog




# @app.get('/blog', response_model=List[schemas.ShowBlog],tags=['blogs'])
# def all(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs









