from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from app import db
from app.models.usuario import Usuario
from app.forms.auth_form import LoginForm, RegistroForm, EditarUsuarioForm, CambiarPasswordForm
from functools import wraps

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


def admin_required(f):
    """Decorador para requerir permisos de administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.es_admin():
            flash('No tienes permisos para acceder a esta página.', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


def gerente_required(f):
    """Decorador para requerir permisos de gerente o superior"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.es_gerente():
            flash('No tienes permisos para acceder a esta página.', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(username=form.username.data).first()
        
        if usuario is None or not usuario.check_password(form.password.data):
            flash('Usuario o contraseña incorrectos', 'danger')
            return redirect(url_for('auth.login'))
        
        if not usuario.activo:
            flash('Tu cuenta está desactivada. Contacta al administrador.', 'warning')
            return redirect(url_for('auth.login'))
        
        login_user(usuario, remember=form.remember_me.data)
        usuario.actualizar_ultimo_acceso()
        
        flash(f'¡Bienvenido {usuario.nombre}!', 'success')
        
        # Redirigir a la página solicitada o al index
        next_page = request.args.get('next')
        if not next_page or not next_page.startswith('/'):
            next_page = url_for('main.index')
        return redirect(next_page)
    
    return render_template('auth/login.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    """Cerrar sesión"""
    logout_user()
    flash('Has cerrado sesión correctamente', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/usuarios')
@login_required
@admin_required
def listar_usuarios():
    """Lista todos los usuarios (solo admin)"""
    page = request.args.get('page', 1, type=int)
    usuarios = Usuario.query.order_by(Usuario.fecha_creacion.desc()).paginate(
        page=page, per_page=25, error_out=False
    )
    return render_template('auth/listar_usuarios.html', usuarios=usuarios)


@auth_bp.route('/usuarios/nuevo', methods=['GET', 'POST'])
@login_required
@admin_required
def nuevo_usuario():
    """Crear un nuevo usuario (solo admin)"""
    form = RegistroForm()
    if form.validate_on_submit():
        usuario = Usuario(
            username=form.username.data,
            email=form.email.data,
            nombre=form.nombre.data,
            apellidos=form.apellidos.data,
            telefono=form.telefono.data,
            rol=form.rol.data,
            activo=True
        )
        usuario.set_password(form.password.data)
        
        try:
            db.session.add(usuario)
            db.session.commit()
            flash(f'Usuario {usuario.username} creado exitosamente', 'success')
            return redirect(url_for('auth.listar_usuarios'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear el usuario: {str(e)}', 'danger')
    
    return render_template('auth/nuevo_usuario.html', form=form)


@auth_bp.route('/usuarios/<int:id>/editar', methods=['GET', 'POST'])
@login_required
@admin_required
def editar_usuario(id):
    """Editar un usuario existente (solo admin)"""
    usuario = Usuario.query.get_or_404(id)
    form = EditarUsuarioForm(usuario, obj=usuario)
    
    if form.validate_on_submit():
        usuario.username = form.username.data
        usuario.email = form.email.data
        usuario.nombre = form.nombre.data
        usuario.apellidos = form.apellidos.data
        usuario.telefono = form.telefono.data
        usuario.rol = form.rol.data
        usuario.activo = form.activo.data
        usuario.notas = form.notas.data
        
        try:
            db.session.commit()
            flash(f'Usuario {usuario.username} actualizado exitosamente', 'success')
            return redirect(url_for('auth.listar_usuarios'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar el usuario: {str(e)}', 'danger')
    
    return render_template('auth/editar_usuario.html', form=form, usuario=usuario)


@auth_bp.route('/usuarios/<int:id>/eliminar', methods=['POST'])
@login_required
@admin_required
def eliminar_usuario(id):
    """Eliminar un usuario (solo admin)"""
    usuario = Usuario.query.get_or_404(id)
    
    if usuario.id == current_user.id:
        flash('No puedes eliminar tu propio usuario', 'danger')
        return redirect(url_for('auth.listar_usuarios'))
    
    try:
        db.session.delete(usuario)
        db.session.commit()
        flash(f'Usuario {usuario.username} eliminado exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar el usuario: {str(e)}', 'danger')
    
    return redirect(url_for('auth.listar_usuarios'))


@auth_bp.route('/perfil')
@login_required
def perfil():
    """Ver perfil del usuario actual"""
    return render_template('auth/perfil.html', usuario=current_user)


@auth_bp.route('/cambiar-password', methods=['GET', 'POST'])
@login_required
def cambiar_password():
    """Cambiar la contraseña del usuario actual"""
    form = CambiarPasswordForm()
    
    if form.validate_on_submit():
        if not current_user.check_password(form.password_actual.data):
            flash('La contraseña actual es incorrecta', 'danger')
            return redirect(url_for('auth.cambiar_password'))
        
        current_user.set_password(form.password_nueva.data)
        try:
            db.session.commit()
            flash('Contraseña actualizada exitosamente', 'success')
            return redirect(url_for('auth.perfil'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al cambiar la contraseña: {str(e)}', 'danger')
    
    return render_template('auth/cambiar_password.html', form=form)
