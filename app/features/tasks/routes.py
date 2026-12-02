from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.features.tasks import services, tasks_bp
from app.features.tasks.forms import TaskForm


@tasks_bp.route("/")
@login_required
def index():
    q = request.args.get("q", "")
    tasks = services.list_tasks(current_user)
    if q:
        tasks = [t for t in tasks if q.lower() in t.title.lower()]
    pending = len([task for task in tasks if not task.done])
    return render_template(
        "tasks/index.html", tasks=tasks, pending=pending, done=len(tasks) - pending, query=q
    )


@tasks_bp.route("/stats")
@login_required
def stats():
    pending_tasks = [task for task in services.list_tasks(current_user) if not task.done]
    return render_template(
        "tasks/stats.html",
        stats=services.task_stats(current_user),
        pending_tasks=pending_tasks,
    )


@tasks_bp.route("/count")
@login_required
def count_query():
    state = request.args.get("state", "pending")
    tasks = services.list_tasks(current_user)
    if state == "pending":
        valores = sum(1 for t in tasks if not t.done)
    elif state == "done":
        valores = sum(1 for t in tasks if t.done)
    elif state == "all":
        valores = len(tasks)
    else:
        return "Estado no válido: usa pending, done o all", 400
    return f"{valores} de {len(tasks)}"


@tasks_bp.route("/new", methods=["GET", "POST"])
@login_required
def create():
    form = TaskForm()
    if form.validate_on_submit():
        task = services.create_task(current_user, form.title.data, form.description.data)
        flash(f"Tarea creada: «{task.title}».", "success")
        return redirect(url_for("tasks.index"))
    return render_template("tasks/form.html", form=form, title="Nueva tarea")


@tasks_bp.route("/<int:task_id>")
@login_required
def detail(task_id):
    task = services.get_task(current_user, task_id)
    if task is None:
        return abort(404)
    return render_template("tasks/details.html", task=task)


@tasks_bp.route("/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit(task_id):
    task = services.get_task(current_user, task_id)
    if task is None:
        abort(404)

    form = TaskForm(obj=task)  # rellena el formulario con los datos de la tarea
    if form.validate_on_submit():
        services.update_task(task, form.title.data, form.description.data)
        flash("Tarea actualizada.", "success")
        return redirect(url_for("tasks.index"))
    return render_template("tasks/form.html", form=form, title="Editar tarea")


@tasks_bp.route("/<int:task_id>/delete", methods=["POST"])
@login_required
def delete(task_id):
    task = services.get_task(current_user, task_id)
    if task is None:
        abort(404)

    services.delete_task(task)
    flash("Tarea eliminada.", "info")
    return redirect(url_for("tasks.index"))
