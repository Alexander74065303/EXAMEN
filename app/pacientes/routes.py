from flask import render_template
from flask import request
from flask import redirect

from app.pacientes import bp_pacientes
from app.models import Paciente
from app import db


@bp_pacientes.route('/')
def index():

    pacientes = Paciente.query.all()

    return render_template(
        'pacientes/index.html',
        pacientes=pacientes
    )


@bp_pacientes.route(
    '/crear',
    methods=['GET', 'POST']
)
def crear():

    if request.method == 'POST':

        paciente = Paciente(
            nombre=request.form['nombre'],
            telefono=request.form['telefono']
        )

        db.session.add(paciente)
        db.session.commit()

        return redirect('/pacientes')

    return render_template(
        'pacientes/crear.html'
    )


@bp_pacientes.route(
    '/editar/<int:id>',
    methods=['GET', 'POST']
)
def editar(id):

    paciente = Paciente.query.get_or_404(id)

    if request.method == 'POST':

        paciente.nombre = request.form['nombre']
        paciente.telefono = request.form['telefono']

        db.session.commit()

        return redirect('/pacientes')

    return render_template(
        'pacientes/editar.html',
        paciente=paciente
    )


@bp_pacientes.route(
    '/eliminar/<int:id>'
)
def eliminar(id):

    paciente = Paciente.query.get_or_404(id)

    db.session.delete(paciente)
    db.session.commit()

    return redirect('/pacientes')