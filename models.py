from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class MediaType(db.Model):
    __tablename__ = 'MediaTypes'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False, unique=True)
    media = db.relationship('Media', backref='media_type')


class Genre(db.Model):
    __tablename__ = 'Genres'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False, unique=True)


class Status(db.Model):
    __tablename__ = 'Statuses'
    id = db.Column(db.Integer, primary_key=True)
    label = db.Column(db.Text, nullable=False, unique=True)
    media = db.relationship('Media', backref='status')


class Tag(db.Model):
    __tablename__ = 'Tags'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False, unique=True)


media_genres = db.Table(
    'MediaGenres',
    db.Column('media_id', db.Integer, db.ForeignKey('Media.id', ondelete='CASCADE'), primary_key=True),
    db.Column('genre_id', db.Integer, db.ForeignKey('Genres.id', ondelete='CASCADE'), primary_key=True)
)

media_tags = db.Table(
    'MediaTags',
    db.Column('media_id', db.Integer, db.ForeignKey('Media.id', ondelete='CASCADE'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('Tags.id', ondelete='CASCADE'), primary_key=True)
)


class Media(db.Model):
    __tablename__ = 'Media'

    __table_args__ = (
        db.CheckConstraint('rating >= 1 AND rating <= 10', name='rating_range'),
    )

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text, nullable=False)
    media_type_id = db.Column(db.Integer, db.ForeignKey('MediaTypes.id'), nullable=False)
    status_id = db.Column(db.Integer, db.ForeignKey('Statuses.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=True)
    start_date = db.Column(db.Date, nullable=True)
    end_date = db.Column(db.Date, nullable=True)
    notes = db.Column(db.Text, nullable=True)

    genres = db.relationship('Genre', secondary=media_genres, backref='media')
    tags = db.relationship('Tag', secondary=media_tags, backref='media')
