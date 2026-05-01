import os
from flask import Flask
from sqlalchemy import text
from models import db


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev'

    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        # SQLAlchemy requires postgresql+pg8000://, Railway provides postgres://
        database_url = database_url.replace('postgres://', 'postgresql+pg8000://', 1)
        database_url = database_url.replace('postgresql://', 'postgresql+pg8000://', 1)
        app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///media_tracker.db'

    # SERIALIZABLE: prevents dirty reads, non-repeatable reads, and phantom reads
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'isolation_level': 'SERIALIZABLE'}

    db.init_app(app)

    from routes.media import media_bp
    from routes.report import report_bp
    app.register_blueprint(media_bp)
    app.register_blueprint(report_bp)

    with app.app_context():
        db.create_all()
        _create_indexes()
        _auto_seed()

    return app


def _create_indexes():
    with db.engine.connect() as conn:
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_media_media_type_id ON "Media" (media_type_id)'))  # report: type filter
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_media_status_id ON "Media" (status_id)'))          # report: status filter
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_media_rating ON "Media" (rating)'))                # report: rating range
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_media_start_date ON "Media" (start_date)'))        # report: date range
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_mediatags_tag_id ON "MediaTags" (tag_id)'))        # report: tag filter (PK leads with media_id)
        conn.execute(text('CREATE INDEX IF NOT EXISTS ix_mediagenres_genre_id ON "MediaGenres" (genre_id)'))# report: genre filter (same reason)
        conn.commit()


def _auto_seed():
    from models import MediaType, Genre, Status, Tag
    if MediaType.query.first():
        return

    for name in ['Movie', 'Show', 'Manga', 'Video Game']:
        db.session.add(MediaType(name=name))
    for name in ['Action', 'Adventure', 'RPG', 'Horror', 'Romance',
                 'Sci-Fi', 'Comedy', 'Drama', 'Fantasy', 'Thriller',
                 'Puzzle', 'Slice of Life']:
        db.session.add(Genre(name=name))
    for label in ['Completed', 'In Progress', 'Dropped', 'Planning on']:
        db.session.add(Status(label=label))
    for name in ['Favorite', 'Multiplayer', 'Binge-worthy', 'Classic', 'Comfort', 'Underrated']:
        db.session.add(Tag(name=name))
    db.session.commit()


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
