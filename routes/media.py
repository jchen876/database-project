from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for
from models import db, Media, MediaType, Genre, Status, Tag

media_bp = Blueprint('media', __name__)


@media_bp.route('/')
def home():
    return redirect(url_for('media.index'))


@media_bp.route('/media')
def index():
    media = Media.query.all()
    return render_template('media/index.html', media=media)


@media_bp.route('/media/add', methods=['GET', 'POST'])
def add():
    media_types = MediaType.query.all()
    genres = Genre.query.all()
    statuses = Status.query.all()
    tags = Tag.query.all()

    if request.method == 'POST':
        rating = request.form.get('rating') or None
        start_date = request.form.get('start_date') or None
        end_date = request.form.get('end_date') or None
        genre_ids = request.form.getlist('genre_ids')
        tag_ids = request.form.getlist('tag_ids')

        entry = Media(
            title=request.form['title'],
            media_type_id=request.form['media_type_id'],
            status_id=request.form['status_id'],
            rating=int(rating) if rating else None,
            start_date=date.fromisoformat(start_date) if start_date else None,
            end_date=date.fromisoformat(end_date) if end_date else None,
            notes=request.form.get('notes') or None,
        )

        entry.genres = Genre.query.filter(Genre.id.in_(genre_ids)).all()
        entry.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()

        try:
            db.session.add(entry)
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return redirect(url_for('media.index'))

    return render_template('media/form.html',
                           media_types=media_types,
                           genres=genres,
                           statuses=statuses,
                           tags=tags,
                           entry=None)


@media_bp.route('/media/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    entry = db.get_or_404(Media, id)
    media_types = MediaType.query.all()
    genres = Genre.query.all()
    statuses = Status.query.all()
    tags = Tag.query.all()

    if request.method == 'POST':
        rating = request.form.get('rating') or None
        start_date = request.form.get('start_date') or None
        end_date = request.form.get('end_date') or None
        genre_ids = request.form.getlist('genre_ids')
        tag_ids = request.form.getlist('tag_ids')

        entry.title = request.form['title']
        entry.media_type_id = request.form['media_type_id']
        entry.status_id = request.form['status_id']
        entry.rating = int(rating) if rating else None
        entry.start_date = date.fromisoformat(start_date) if start_date else None
        entry.end_date = date.fromisoformat(end_date) if end_date else None
        entry.notes = request.form.get('notes') or None
        entry.genres = Genre.query.filter(Genre.id.in_(genre_ids)).all()
        entry.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()

        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return redirect(url_for('media.index'))

    return render_template('media/form.html',
                           media_types=media_types,
                           genres=genres,
                           statuses=statuses,
                           tags=tags,
                           entry=entry)


@media_bp.route('/media/<int:id>/delete', methods=['GET', 'POST'])
def delete(id):
    entry = db.get_or_404(Media, id)

    if request.method == 'POST':
        try:
            db.session.delete(entry)
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise
        return redirect(url_for('media.index'))

    return render_template('media/delete.html', entry=entry)
