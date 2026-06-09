from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required

bp_core = Blueprint('core', __name__, template_folder='templates')

@bp_core.route('/')
def index():
    return redirect(url_for('auth.login'))

@bp_core.route('/inicio')
@login_required
def inicio():
    return render_template('core/inicio.html')