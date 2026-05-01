from app import create_app
from models import db, MediaType, Genre, Status, Tag


def seed():
    app = create_app()
    with app.app_context():
        if MediaType.query.first():
            print("Already seeded, skipping.")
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
        print("Seeded successfully.")


if __name__ == '__main__':
    seed()
