"""
Controlador de Configuración del Sistema
"""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from werkzeug.utils import secure_filename
import os
from app import db
from app.models.configuracion import Configuracion
from app.forms.configuracion_form import ConfiguracionForm
from app.controllers.auth import admin_required

configuracion_bp = Blueprint('configuracion', __name__, url_prefix='/configuracion')


@configuracion_bp.route('/', methods=['GET', 'POST'])
@login_required
@admin_required
def editar():
    """Editar la configuración del sistema"""
    config = Configuracion.obtener_configuracion()
    form = ConfiguracionForm()
    
    if request.method == 'GET':
        form.nombre_empresa.data = config.nombre_empresa
    
    if form.validate_on_submit():
        try:
            # Actualizar nombre de empresa
            config.nombre_empresa = form.nombre_empresa.data
            
            # Procesar logo de empresa
            logo_file = request.files.get('logo_empresa')
            if logo_file and logo_file.filename:
                filename = secure_filename(logo_file.filename)
                # Añadir timestamp para evitar cache
                from datetime import datetime
                timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
                filename = f'logo_{timestamp}_{filename}'
                
                # Crear directorio si no existe
                upload_folder = os.path.join('app', 'static', 'img', 'empresa')
                os.makedirs(upload_folder, exist_ok=True)
                
                filepath = os.path.join(upload_folder, filename)
                logo_file.save(filepath)
                
                # Eliminar logo anterior si existe
                if config.logo_empresa and os.path.exists(os.path.join('app', 'static', config.logo_empresa)):
                    try:
                        os.remove(os.path.join('app', 'static', config.logo_empresa))
                    except:
                        pass
                
                config.logo_empresa = f'img/empresa/{filename}'
            
            # Procesar icono de empresa
            icono_file = request.files.get('icono_empresa')
            if icono_file and icono_file.filename:
                filename = secure_filename(icono_file.filename)
                # Añadir timestamp para evitar cache
                from datetime import datetime
                timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
                filename = f'icono_{timestamp}_{filename}'
                
                # Crear directorio si no existe
                upload_folder = os.path.join('app', 'static', 'img', 'empresa')
                os.makedirs(upload_folder, exist_ok=True)
                
                filepath = os.path.join(upload_folder, filename)
                icono_file.save(filepath)
                
                # Eliminar icono anterior si existe
                if config.icono_empresa and os.path.exists(os.path.join('app', 'static', config.icono_empresa)):
                    try:
                        os.remove(os.path.join('app', 'static', config.icono_empresa))
                    except:
                        pass
                
                config.icono_empresa = f'img/empresa/{filename}'
            
            db.session.commit()
            flash('Configuración actualizada correctamente', 'success')
            return redirect(url_for('configuracion.editar'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al guardar la configuración: {str(e)}', 'danger')
    
    return render_template('configuracion/editar.html', form=form, config=config)


@configuracion_bp.route('/eliminar-logo', methods=['POST'])
@login_required
@admin_required
def eliminar_logo():
    """Eliminar el logo de la empresa"""
    try:
        config = Configuracion.obtener_configuracion()
        
        if config.logo_empresa:
            # Eliminar archivo físico
            filepath = os.path.join('app', 'static', config.logo_empresa)
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                except:
                    pass
            
            # Eliminar referencia en BD
            config.logo_empresa = None
            db.session.commit()
            flash('Logo eliminado correctamente', 'success')
        else:
            flash('No hay logo para eliminar', 'warning')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar el logo: {str(e)}', 'danger')
    
    return redirect(url_for('configuracion.editar'))


@configuracion_bp.route('/eliminar-icono', methods=['POST'])
@login_required
@admin_required
def eliminar_icono():
    """Eliminar el icono de la empresa"""
    try:
        config = Configuracion.obtener_configuracion()
        
        if config.icono_empresa:
            # Eliminar archivo físico
            filepath = os.path.join('app', 'static', config.icono_empresa)
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                except:
                    pass
            
            # Eliminar referencia en BD
            config.icono_empresa = None
            db.session.commit()
            flash('Icono eliminado correctamente', 'success')
        else:
            flash('No hay icono para eliminar', 'warning')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar el icono: {str(e)}', 'danger')
    
    return redirect(url_for('configuracion.editar'))
