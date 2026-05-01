from flask import Blueprint, render_template, request
from models import db, Media, MediaType, Genre, Status, Tag

report_bp = Blueprint('report', __name__)


@report_bp.route('/report', methods=['GET', 'POST'])
def index():
    media_types = MediaType.query.all()
    genres = Genre.query.all()
    statuses = Status.query.all()
    tags = Tag.query.all()

    results = []
    stats = None

    selected = {
        'media_type_id': '',
        'status_id': '',
        'genre_ids': [],
        'tag_ids': [],
        'start_date_from': '',
        'start_date_to': '',
        'rating_min': '',
        'rating_max': '',
    }

    if request.method == 'POST':
        selected['media_type_id'] = request.form.get('media_type_id', '')
        selected['status_id'] = request.form.get('status_id', '')
        selected['genre_ids'] = request.form.getlist('genre_ids')
        selected['tag_ids'] = request.form.getlist('tag_ids')
        selected['start_date_from'] = request.form.get('start_date_from', '')
        selected['start_date_to'] = request.form.get('start_date_to', '')
        selected['rating_min'] = request.form.get('rating_min', '')
        selected['rating_max'] = request.form.get('rating_max', '')

        query = Media.query

        if selected['media_type_id']:
            query = query.filter(Media.media_type_id == selected['media_type_id'])

        if selected['status_id']:
            query = query.filter(Media.status_id == selected['status_id'])

        if selected['genre_ids']:
            query = query.filter(Media.genres.any(Genre.id.in_(selected['genre_ids'])))

        if selected['tag_ids']:
            for tag_id in selected['tag_ids']:
                query = query.filter(Media.tags.any(Tag.id == tag_id))

        if selected['start_date_from']:
            query = query.filter(Media.start_date >= selected['start_date_from'])

        if selected['start_date_to']:
            query = query.filter(Media.start_date <= selected['start_date_to'])

        if selected['rating_min']:
            query = query.filter(Media.rating >= int(selected['rating_min']))

        if selected['rating_max']:
            query = query.filter(Media.rating <= int(selected['rating_max']))

        results = query.all()

        total = len(results)
        rated = [m for m in results if m.rating is not None]
        avg_rating = round(sum(m.rating for m in rated) / len(rated), 2) if rated else None
        completed_count = sum(1 for m in results if m.status.label == 'Completed')
        completion_rate = round(completed_count / total * 100, 1) if total > 0 else 0

        stats = {
            'total': total,
            'avg_rating': avg_rating if avg_rating is not None else 'N/A',
            'completion_rate': completion_rate,
            'completed_count': completed_count,
        }

    return render_template('report/index.html',
                           media_types=media_types,
                           genres=genres,
                           statuses=statuses,
                           tags=tags,
                           results=results,
                           stats=stats,
                           selected=selected)
