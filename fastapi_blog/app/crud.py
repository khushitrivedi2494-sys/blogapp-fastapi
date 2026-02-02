from sqlalchemy.orm import Session
from . import models, schemas

def create_post(db: Session, post: schemas.PostCreate):
    db_post = models.Post(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_post(db: Session, post_id: int):
    return db.query(models.Post).filter(models.Post.id == post_id).first()

def get_posts_filtered(
    db: Session,
    author: str | None = None,
    search: str | None = None,
    limit: int = 10,
    skip: int = 0
):
    query = db.query(models.Post)

    if author:
        query = query.filter(models.Post.author.ilike(f"%{author}%"))

    if search:
        query = query.filter(models.Post.title.ilike(f"%{search}%"))

    return query.offset(skip).limit(limit).all()

def update_post(db: Session, post_id: int, post: schemas.PostCreate):
    db_post = get_post(db, post_id)
    if not db_post:
        return None

    for key, value in post.dict().items():
        setattr(db_post, key, value)

    db.commit()
    db.refresh(db_post)
    return db_post

def delete_post(db: Session, post_id: int):
    db_post = get_post(db, post_id)
    if not db_post:
        return None

    db.delete(db_post)
    db.commit()
    return db_post
