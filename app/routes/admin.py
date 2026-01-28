from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.models import db, Movie, Series, Category
from app.utils.decorators import admin_required
import os
from werkzeug.utils import secure_filename
from flask import current_app
from app.forms.movie_forms import MovieForm
from app.forms.series_forms import SeriesForm
from app.forms.category_forms import CategoryForm
from app.forms.user_forms import UserForm
from app.models import User, UserMovie, UserSeries
from wtforms.validators import Optional
from sqlalchemy import func

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# === PÁGINA PRINCIPAL DEL PANEL ===
@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    movies_count = Movie.query.count()
    series_count = Series.query.count()
    categories_count = Category.query.count()
    users_count = User.query.count()
    return render_template("admin/dashboard.html",
                           movies_count=movies_count,
                           series_count=series_count,
                           categories_count=categories_count,
                           users_count=users_count)

# === LISTAR PELÍCULAS ===
@admin_bp.route("/movies")
@login_required
@admin_required
def list_movies():
    movies = Movie.query.order_by(Movie.title).all()
    return render_template("admin/movies_list.html", movies=movies)

# AÑADIR, EDITAR, ELIMINAR PELICULAS
# === NUEVA PELÍCULA ===
@admin_bp.route("/movies/new", methods=["GET", "POST"])
@login_required
@admin_required
def new_movie():
    form = MovieForm()
    form.set_category_choices()

    if form.validate_on_submit():
        filename = None
        if form.poster_path.data:
            file = form.poster_path.data
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.root_path, "static", "uploads", filename))

        movie = Movie(
            title=form.title.data,
            synopsis=form.synopsis.data,
            duration=form.duration.data,
            category_id=form.category_id.data if form.category_id.data != 0 else None,
            poster_path=f"/static/uploads/{filename}" if filename else None
        )
        db.session.add(movie)
        db.session.commit()
        flash("Película añadida correctamente.", "success")
        return redirect(url_for("admin.list_movies"))

    return render_template("admin/movie_form.html", form=form, action="Nueva película")

# === EDITAR PELÍCULA ===
@admin_bp.route("/movies/edit/<int:movie_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_movie(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    form = MovieForm(obj=movie)
    form.set_category_choices()

    if form.validate_on_submit():
        movie.title = form.title.data
        movie.synopsis = form.synopsis.data
        movie.duration = form.duration.data
        movie.category_id = form.category_id.data if form.category_id.data != 0 else None

        if form.poster_path.data:
            file = form.poster_path.data
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.root_path, "static", "uploads", filename))
            movie.poster_path = f"/static/uploads/{filename}"

        db.session.commit()
        flash("Película actualizada.", "success")
        return redirect(url_for("admin.list_movies"))

    return render_template("admin/movie_form.html", form=form, action="Editar película")

# === ELIMINAR PELÍCULA ===
@admin_bp.route("/movies/delete/<int:movie_id>", methods=["POST"])
@login_required
@admin_required
def delete_movie(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    db.session.delete(movie)
    db.session.commit()
    flash("Película eliminada.", "info")
    return redirect(url_for("admin.list_movies"))


# AÑADIR, EDITAR, ELIMINAR SERIES
# === LISTAR SERIES ===
@admin_bp.route("/series")
@login_required
@admin_required
def list_series():
    series = Series.query.order_by(Series.title).all()
    return render_template("admin/series_list.html", series=series)

# === NUEVA SERIE ===
@admin_bp.route("/series/new", methods=["GET", "POST"])
@login_required
@admin_required
def new_series():
    form = SeriesForm()
    form.set_category_choices()

    if form.validate_on_submit():
        filename = None
        if form.poster_path.data:
            from werkzeug.utils import secure_filename
            import os
            from flask import current_app
            file = form.poster_path.data
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.root_path, "static", "uploads", filename))

        s = Series(
            title=form.title.data,
            synopsis=form.synopsis.data,
            episode_duration=form.episode_duration.data,
            num_episodes=form.num_episodes.data,
            num_seasons=form.num_seasons.data,
            category_id=form.category_id.data if form.category_id.data != 0 else None,
            poster_path=f"/static/uploads/{filename}" if filename else None
        )
        db.session.add(s)
        db.session.commit()
        flash("Serie añadida correctamente.", "success")
        return redirect(url_for("admin.list_series"))

    return render_template("admin/series_form.html", form=form, action="Nueva serie")

# === EDITAR SERIE ===
@admin_bp.route("/series/edit/<int:series_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_series(series_id):
    s = Series.query.get_or_404(series_id)
    form = SeriesForm(obj=s)
    form.set_category_choices()

    if form.validate_on_submit():
        s.title = form.title.data
        s.synopsis = form.synopsis.data
        s.episode_duration = form.episode_duration.data
        s.num_episodes = form.num_episodes.data
        s.num_seasons = form.num_seasons.data
        s.category_id = form.category_id.data if form.category_id.data != 0 else None

        if form.poster_path.data:
            from werkzeug.utils import secure_filename
            import os
            from flask import current_app
            file = form.poster_path.data
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.root_path, "static", "uploads", filename))
            s.poster_path = f"/static/uploads/{filename}"

        db.session.commit()
        flash("Serie actualizada.", "success")
        return redirect(url_for("admin.list_series"))

    return render_template("admin/series_form.html", form=form, action="Editar serie")

# === ELIMINAR SERIE ===
@admin_bp.route("/series/delete/<int:series_id>", methods=["POST"])
@login_required
@admin_required
def delete_series(series_id):
    s = Series.query.get_or_404(series_id)
    db.session.delete(s)
    db.session.commit()
    flash("Serie eliminada.", "info")
    return redirect(url_for("admin.list_series"))

# AÑADIR, EDITAR, ELIMINAR CATEGORIAS
# === LISTAR CATEGORÍAS ===
@admin_bp.route("/categories")
@login_required
@admin_required
def list_categories():
    categories = Category.query.order_by(Category.name).all()
    return render_template("admin/categories_list.html", categories=categories)

# === NUEVA CATEGORÍA ===
@admin_bp.route("/categories/new", methods=["GET", "POST"])
@login_required
@admin_required
def new_category():
    form = CategoryForm()
    if form.validate_on_submit():
        c = Category(name=form.name.data)
        db.session.add(c)
        db.session.commit()
        flash("Categoría añadida correctamente.", "success")
        return redirect(url_for("admin.list_categories"))
    return render_template("admin/category_form.html", form=form, action="Nueva categoría")

# === EDITAR CATEGORÍA ===
@admin_bp.route("/categories/edit/<int:category_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_category(category_id):
    c = Category.query.get_or_404(category_id)
    form = CategoryForm(obj=c)
    if form.validate_on_submit():
        c.name = form.name.data
        db.session.commit()
        flash("Categoría actualizada.", "success")
        return redirect(url_for("admin.list_categories"))
    return render_template("admin/category_form.html", form=form, action="Editar categoría")

# === ELIMINAR CATEGORÍA ===
@admin_bp.route("/categories/delete/<int:category_id>", methods=["POST"])
@login_required
@admin_required
def delete_category(category_id):
    c = Category.query.get_or_404(category_id)
    db.session.delete(c)
    db.session.commit()
    flash("Categoría eliminada.", "info")
    return redirect(url_for("admin.list_categories"))

# === LISTAR USUARIOS ===
@admin_bp.route("/users")
@login_required
@admin_required
def list_users():
    users = User.query.order_by(User.username).all()

    # Calcular tiempo total visto por usuario
    user_stats = []
    for user in users:
        total_minutes = 0
        movies_watched = 0
        series_watched = 0

        # Películas vistas por el usuario
        for um in UserMovie.query.filter_by(user_id=user.id, viewed=True).all():
            if um.movie and um.movie.duration:
                total_minutes += um.movie.duration
                movies_watched += 1

        # Series vistas por el usuario
        for us in UserSeries.query.filter_by(user_id=user.id, viewed=True).all():
            if us.series and us.series.episode_duration and us.series.num_episodes:
                total_minutes += us.series.episode_duration * us.series.num_episodes
                series_watched += 1

        user_stats.append({
            "user": user,
            "total_minutes": total_minutes,
            "movies_watched": movies_watched,
            "series_watched": series_watched
        })
    # Preparar datos para el gráfico
    chart_labels = [u["user"].username for u in user_stats]
    chart_data = [u["total_minutes"] for u in user_stats]
    return render_template(
        "admin/users_list.html",
        user_stats=user_stats,
        chart_labels=chart_labels,
        chart_data=chart_data
    )


# === CREAR NUEVO USUARIO ===
@admin_bp.route("/users/new", methods=["GET", "POST"])
@login_required
@admin_required
def new_user():
    form = UserForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            role=form.role.data
        )
        if form.password.data:
            user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Usuario creado correctamente.", "success")
        return redirect(url_for("admin.list_users"))

    return render_template("admin/user_form.html", form=form, action="Nuevo usuario")


# === EDITAR USUARIO EXISTENTE ===
@admin_bp.route("/users/<int:user_id>/edit", methods=["GET", "POST"])
@login_required
@admin_required
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserForm(obj=user)

    # No requerimos password para editar
    form.password.validators = [Optional()]

    if form.validate_on_submit():
        user.username = form.username.data
        user.email = form.email.data
        user.role = form.role.data
        if form.password.data:  # Cambiar contraseña si se indicó una nueva
            user.set_password(form.password.data)

        db.session.commit()
        flash("Usuario actualizado correctamente.", "success")
        return redirect(url_for("admin.list_users"))

    return render_template("admin/user_form.html", form=form, action="Editar usuario")


# === ELIMINAR USUARIO ===
@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)

    # Borrar sus registros asociados de favoritos/vistas
    UserMovie.query.filter_by(user_id=user.id).delete()
    UserSeries.query.filter_by(user_id=user.id).delete()

    db.session.delete(user)
    db.session.commit()

    flash("Usuario eliminado correctamente.", "success")
    return redirect(url_for("admin.list_users"))

