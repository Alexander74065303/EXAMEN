from flask import render_template
from flask import request
from flask import redirect

from app.citas import bp_citas
from app.models import Cita
from app.models import Medico
from app.models import Paciente
from app import db


@bp_citas.route('/')
def index():

    citas = Cita.query.all()

    return render_template(
        'citas/index.html',
        citas=citas
    )


@bp_citas.route(
    '/crear',
    methods=['GET', 'POST']
)
def crear():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        cita = Cita(
            fecha=request.form['fecha'],
            hora=request.form['hora'],
            medico_id=request.form['medico_id'],
            paciente_id=request.form['paciente_id']
        )

        db.session.add(cita)
        db.session.commit()

        return redirect('/citas')

    return render_template(
        'citas/crear.html',
        medicos=medicos,
        pacientes=pacientes
    )


@bp_citas.route(
    '/editar/<int:id>',
    methods=['GET', 'POST']
)
def editar(id):

    cita = Cita.query.get_or_404(id)

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        cita.fecha = request.form['fecha']
        cita.hora = request.form['hora']
        cita.medico_id = request.form['medico_id']
        cita.paciente_id = request.form['paciente_id']

        db.session.commit()

        return redirect('/citas')

    return render_template(
        'citas/editar.html',
        cita=cita,
        medicos=medicos,
        pacientes=pacientes
    )


@bp_citas.route(
    '/eliminar/<int:id>'
)
def eliminar(id):

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    return redirect('/citas')