"""
Servicio para generación de PDFs modernos para documentos
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from io import BytesIO
from datetime import datetime
from config import Config
import os


class PDFService:
    """Servicio para generar PDFs modernos"""
    
    @staticmethod
    def _obtener_configuracion():
        """Obtener la configuración del sistema para usar en PDFs"""
        from app.models.configuracion import Configuracion
        return Configuracion.obtener_configuracion()
    
    @staticmethod
    def _obtener_logo_path():
        """Obtener la ruta absoluta del logo de la empresa"""
        config = PDFService._obtener_configuracion()
        if config.logo_empresa:
            # Convertir la ruta relativa a absoluta
            return os.path.join('app', 'static', config.logo_empresa)
        return None
    
    @staticmethod
    def generar_factura(factura):
        """Genera PDF moderno de una factura"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, 
                                rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)
        
        # Elementos del documento
        elements = []
        
        # Estilos
        styles = getSampleStyleSheet()
        style_title = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=20,
            alignment=TA_LEFT,
            fontName='Helvetica-Bold'
        )
        style_heading = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        )
        style_normal = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#2c3e50')
        )
        
        # Obtener configuración del sistema
        config_sistema = PDFService._obtener_configuracion()
        logo_path = PDFService._obtener_logo_path()
        
        # Logo y encabezado con información de empresa
        if logo_path and os.path.exists(logo_path):
            try:
                logo = Image(logo_path, width=3*cm, height=1.5*cm, kind='proportional')
                header_data = [
                    [logo, Paragraph(f'<b>FACTURA {factura.numero}</b>', style_title)],
                    [Paragraph(f'<b>{config_sistema.nombre_empresa}</b><br/>'
                              f'{Config.EMPRESA_DIRECCION}<br/>'
                              f'{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}<br/>'
                              f'CIF: {Config.EMPRESA_CIF}<br/>'
                              f'Tel: {Config.EMPRESA_TELEFONO}<br/>'
                              f'Email: {Config.EMPRESA_EMAIL}', style_normal),
                     Paragraph(f'<b>Fecha:</b> {factura.fecha.strftime("%d/%m/%Y")}<br/>'
                              f'<b>Vencimiento:</b> {factura.fecha_vencimiento.strftime("%d/%m/%Y") if factura.fecha_vencimiento else "N/A"}<br/>'
                              f'<b>Estado:</b> {factura.estado.upper()}', style_normal)]
                ]
            except:
                # Si hay error con el logo, usar formato sin logo
                header_data = [
                    [Paragraph(f'<b>{config_sistema.nombre_empresa}</b>', style_heading),
                     Paragraph(f'<b>FACTURA {factura.numero}</b>', style_title)],
                    [Paragraph(f'{Config.EMPRESA_DIRECCION}<br/>'
                              f'{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}<br/>'
                              f'CIF: {Config.EMPRESA_CIF}<br/>'
                              f'Tel: {Config.EMPRESA_TELEFONO}<br/>'
                              f'Email: {Config.EMPRESA_EMAIL}', style_normal),
                     Paragraph(f'<b>Fecha:</b> {factura.fecha.strftime("%d/%m/%Y")}<br/>'
                              f'<b>Vencimiento:</b> {factura.fecha_vencimiento.strftime("%d/%m/%Y") if factura.fecha_vencimiento else "N/A"}<br/>'
                              f'<b>Estado:</b> {factura.estado.upper()}', style_normal)]
                ]
        else:
            # Sin logo
            header_data = [
                [Paragraph(f'<b>{config_sistema.nombre_empresa}</b>', style_heading),
                 Paragraph(f'<b>FACTURA {factura.numero}</b>', style_title)],
                [Paragraph(f'{Config.EMPRESA_DIRECCION}<br/>'
                          f'{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}<br/>'
                          f'CIF: {Config.EMPRESA_CIF}<br/>'
                          f'Tel: {Config.EMPRESA_TELEFONO}<br/>'
                          f'Email: {Config.EMPRESA_EMAIL}', style_normal),
                 Paragraph(f'<b>Fecha:</b> {factura.fecha.strftime("%d/%m/%Y")}<br/>'
                          f'<b>Vencimiento:</b> {factura.fecha_vencimiento.strftime("%d/%m/%Y") if factura.fecha_vencimiento else "N/A"}<br/>'
                          f'<b>Estado:</b> {factura.estado.upper()}', style_normal)]
            ]
        
        header_table = Table(header_data, colWidths=[9*cm, 8*cm])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('BACKGROUND', (1, 0), (1, 0), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (1, 0), (1, 0), colors.white),
            ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ]))
        
        elements.append(header_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Información del cliente
        elements.append(Paragraph('<b>CLIENTE</b>', style_heading))
        
        cliente_data = [
            [Paragraph(f'<b>{factura.cliente.nombre}</b>', style_normal)],
            [Paragraph(f'CIF/NIF: {factura.cliente.cif_nif}', style_normal)],
            [Paragraph(f'{factura.cliente.direccion}', style_normal)],
            [Paragraph(f'{factura.cliente.codigo_postal} - {factura.cliente.ciudad}', style_normal)],
            [Paragraph(f'Tel: {factura.cliente.telefono or "N/A"} | Email: {factura.cliente.email or "N/A"}', style_normal)],
        ]
        
        cliente_table = Table(cliente_data, colWidths=[17*cm])
        cliente_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ecf0f1')),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
        ]))
        
        elements.append(cliente_table)
        elements.append(Spacer(1, 0.8*cm))
        
        # Líneas de factura
        elements.append(Paragraph('<b>DETALLE</b>', style_heading))
        
        # Encabezado de tabla
        lineas_data = [[
            Paragraph('<b>Producto</b>', style_normal),
            Paragraph('<b>Cantidad</b>', style_normal),
            Paragraph('<b>Precio</b>', style_normal),
            Paragraph('<b>Desc. %</b>', style_normal),
            Paragraph('<b>Total</b>', style_normal)
        ]]
        
        # Líneas de productos
        for linea in factura.lineas:
            lineas_data.append([
                Paragraph(linea.producto.nombre if linea.producto else linea.descripcion, style_normal),
                Paragraph(f'{linea.cantidad:.0f}', style_normal),
                Paragraph(f'{linea.precio_unitario:.2f} €', style_normal),
                Paragraph(f'{linea.descuento_porcentaje:.0f}%', style_normal),
                Paragraph(f'{linea.importe:.2f} €', style_normal)
            ])
        
        lineas_table = Table(lineas_data, colWidths=[8*cm, 2*cm, 2.5*cm, 2*cm, 2.5*cm])
        lineas_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
            ('ALIGN', (0, 0), (0, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('TOPPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ]))
        
        elements.append(lineas_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Totales
        totales_data = [
            ['', '', '', Paragraph('<b>Subtotal:</b>', style_normal), Paragraph(f'{factura.subtotal:.2f} €', style_normal)],
        ]
        
        if factura.descuento_importe > 0:
            totales_data.append([
                '', '', '', 
                Paragraph(f'<b>Descuento ({factura.descuento_porcentaje:.0f}%):</b>', style_normal),
                Paragraph(f'-{factura.descuento_importe:.2f} €', style_normal)
            ])
        
        totales_data.extend([
            ['', '', '', Paragraph('<b>Base Imponible:</b>', style_normal), Paragraph(f'{factura.base_imponible:.2f} €', style_normal)],
            ['', '', '', Paragraph(f'<b>IVA ({factura.iva_porcentaje:.0f}%):</b>', style_normal), Paragraph(f'{factura.iva_importe:.2f} €', style_normal)],
            ['', '', '', Paragraph('<b>TOTAL:</b>', style_heading), Paragraph(f'<b>{factura.total:.2f} €</b>', style_heading)],
        ])
        
        totales_table = Table(totales_data, colWidths=[6*cm, 2*cm, 3*cm, 3.5*cm, 2.5*cm])
        totales_table.setStyle(TableStyle([
            ('ALIGN', (3, 0), (-1, -1), 'RIGHT'),
            ('BACKGROUND', (3, -1), (-1, -1), colors.HexColor('#2ecc71')),
            ('TEXTCOLOR', (3, -1), (-1, -1), colors.white),
            ('FONTNAME', (3, -1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (3, -1), (-1, -1), 12),
            ('LEFTPADDING', (3, 0), (-1, -1), 12),
            ('RIGHTPADDING', (3, 0), (-1, -1), 12),
            ('TOPPADDING', (3, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (3, 0), (-1, -1), 8),
        ]))
        
        elements.append(totales_table)
        elements.append(Spacer(1, 1*cm))
        
        # Información adicional
        if factura.observaciones:
            elements.append(Paragraph('<b>OBSERVACIONES</b>', style_heading))
            elements.append(Paragraph(factura.observaciones, style_normal))
            elements.append(Spacer(1, 0.5*cm))
        
        # Forma de pago
        if factura.forma_pago:
            elements.append(Paragraph(f'<b>Forma de pago:</b> {factura.forma_pago}', style_normal))
        
        # Pie de página
        elements.append(Spacer(1, 1*cm))
        pie_style = ParagraphStyle(
            'Pie',
            parent=styles['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#7f8c8d'),
            alignment=TA_CENTER
        )
        elements.append(Paragraph(
            f'Documento generado el {datetime.now().strftime("%d/%m/%Y a las %H:%M")}',
            pie_style
        ))
        
        # Construir PDF
        doc.build(elements)
        buffer.seek(0)
        return buffer
    
    @staticmethod
    def generar_oferta(oferta):
        """Genera PDF moderno de una oferta"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4,
                                rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)
        
        elements = []
        styles = getSampleStyleSheet()
        
        # Estilos personalizados
        style_title = ParagraphStyle(
            'Title', parent=styles['Heading1'], fontSize=24,
            textColor=colors.HexColor('#e74c3c'), fontName='Helvetica-Bold'
        )
        style_heading = ParagraphStyle(
            'Heading', parent=styles['Heading2'], fontSize=12,
            textColor=colors.HexColor('#34495e'), fontName='Helvetica-Bold'
        )
        style_normal = ParagraphStyle(
            'Normal', parent=styles['Normal'], fontSize=10,
            textColor=colors.HexColor('#2c3e50')
        )
        
        # Encabezado
        header_data = [
            [Paragraph(f'<b>{Config.EMPRESA_NOMBRE}</b>', style_heading),
             Paragraph(f'<b>OFERTA {oferta.numero}</b>', style_title)],
            [Paragraph(f'{Config.EMPRESA_DIRECCION}<br/>{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}<br/>'
                      f'Tel: {Config.EMPRESA_TELEFONO}', style_normal),
             Paragraph(f'<b>Fecha:</b> {oferta.fecha.strftime("%d/%m/%Y")}<br/>'
                      f'<b>Válida hasta:</b> {oferta.fecha_validez.strftime("%d/%m/%Y")}<br/>'
                      f'<b>Estado:</b> {oferta.estado.upper()}', style_normal)]
        ]
        
        header_table = Table(header_data, colWidths=[9*cm, 8*cm])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('BACKGROUND', (1, 0), (1, 0), colors.HexColor('#e74c3c')),
            ('TEXTCOLOR', (1, 0), (1, 0), colors.white),
            ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
            ('PADDING', (0, 0), (-1, -1), 12),
        ]))
        
        elements.append(header_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Cliente
        elements.append(Paragraph('<b>CLIENTE</b>', style_heading))
        cliente_info = f'<b>{oferta.cliente.nombre}</b><br/>' \
                      f'{oferta.cliente.direccion}<br/>' \
                      f'{oferta.cliente.codigo_postal} - {oferta.cliente.ciudad}'
        elements.append(Paragraph(cliente_info, style_normal))
        elements.append(Spacer(1, 0.8*cm))
        
        # Líneas
        elements.append(Paragraph('<b>DETALLE DE LA OFERTA</b>', style_heading))
        
        lineas_data = [[
            Paragraph('<b>Producto</b>', style_normal),
            Paragraph('<b>Cantidad</b>', style_normal),
            Paragraph('<b>Precio</b>', style_normal),
            Paragraph('<b>Total</b>', style_normal)
        ]]
        
        for linea in oferta.lineas:
            lineas_data.append([
                Paragraph(linea.producto.nombre if linea.producto else linea.descripcion, style_normal),
                f'{linea.cantidad:.0f}',
                f'{linea.precio_unitario:.2f} €',
                f'{linea.importe:.2f} €'
            ])
        
        lineas_table = Table(lineas_data, colWidths=[9*cm, 2*cm, 3*cm, 3*cm])
        lineas_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fef5e7')]),
            ('PADDING', (0, 0), (-1, -1), 8),
        ]))
        
        elements.append(lineas_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Totales
        totales_data = [
            ['', '', Paragraph('<b>Subtotal:</b>', style_normal), f'{oferta.subtotal:.2f} €'],
            ['', '', Paragraph('<b>IVA ({:.0f}%):</b>'.format(oferta.iva_porcentaje), style_normal), f'{oferta.iva_importe:.2f} €'],
            ['', '', Paragraph('<b>TOTAL:</b>', style_heading), Paragraph(f'<b>{oferta.total:.2f} €</b>', style_heading)],
        ]
        
        totales_table = Table(totales_data, colWidths=[7*cm, 4*cm, 3*cm, 3*cm])
        totales_table.setStyle(TableStyle([
            ('ALIGN', (2, 0), (-1, -1), 'RIGHT'),
            ('BACKGROUND', (2, -1), (-1, -1), colors.HexColor('#e74c3c')),
            ('TEXTCOLOR', (2, -1), (-1, -1), colors.white),
            ('PADDING', (2, 0), (-1, -1), 8),
        ]))
        
        elements.append(totales_table)
        
        if oferta.observaciones:
            elements.append(Spacer(1, 0.8*cm))
            elements.append(Paragraph('<b>OBSERVACIONES</b>', style_heading))
            elements.append(Paragraph(oferta.observaciones, style_normal))
        
        doc.build(elements)
        buffer.seek(0)
        return buffer
    
    @staticmethod
    def generar_pedido(pedido):
        """Genera PDF de pedido (adaptado para ventas)"""
        return PDFService._generar_documento_generico(
            pedido, 'PEDIDO', colors.HexColor('#9b59b6')
        )
    
    @staticmethod
    def generar_albaran(albaran):
        """Genera PDF de albarán"""
        return PDFService._generar_documento_generico(
            albaran, 'ALBARÁN', colors.HexColor('#16a085')
        )
    
    @staticmethod
    def generar_factura_compra(factura):
        """Genera PDF de factura de compra"""
        return PDFService._generar_documento_compra(
            factura, 'FACTURA DE COMPRA', colors.HexColor('#e67e22')
        )
    
    @staticmethod
    def generar_pedido_compra(pedido):
        """Genera PDF de pedido de compra"""
        return PDFService._generar_documento_compra(
            pedido, 'PEDIDO DE COMPRA', colors.HexColor('#8e44ad')
        )
    
    @staticmethod
    def generar_albaran_compra(albaran):
        """Genera PDF de albarán de compra"""
        return PDFService._generar_documento_compra(
            albaran, 'ALBARÁN DE COMPRA', colors.HexColor('#16a085')
        )
    
    @staticmethod
    def _generar_documento_generico(documento, tipo, color):
        """Método genérico para generar PDFs de documentos de venta"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4,
                                rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)
        
        elements = []
        styles = getSampleStyleSheet()
        
        style_title = ParagraphStyle(
            'Title', parent=styles['Heading1'], fontSize=24,
            textColor=color, fontName='Helvetica-Bold'
        )
        style_heading = ParagraphStyle(
            'Heading', parent=styles['Heading2'], fontSize=12,
            textColor=colors.HexColor('#34495e'), fontName='Helvetica-Bold'
        )
        style_normal = ParagraphStyle(
            'Normal', parent=styles['Normal'], fontSize=10,
            textColor=colors.HexColor('#2c3e50')
        )
        
        # Obtener configuración del sistema
        config_sistema = PDFService._obtener_configuracion()
        
        # Encabezado
        header_data = [
            [Paragraph(f'<b>{config_sistema.nombre_empresa}</b>', style_heading),
             Paragraph(f'<b>{tipo} {documento.numero}</b>', style_title)],
            [Paragraph(f'{Config.EMPRESA_DIRECCION}<br/>{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}', style_normal),
             Paragraph(f'<b>Fecha:</b> {documento.fecha.strftime("%d/%m/%Y")}<br/>'
                      f'<b>Estado:</b> {documento.estado.upper()}', style_normal)]
        ]
        
        header_table = Table(header_data, colWidths=[9*cm, 8*cm])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('BACKGROUND', (1, 0), (1, 0), color),
            ('TEXTCOLOR', (1, 0), (1, 0), colors.white),
            ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
            ('PADDING', (0, 0), (-1, -1), 12),
        ]))
        
        elements.append(header_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Cliente
        elements.append(Paragraph('<b>CLIENTE</b>', style_heading))
        cliente_info = f'<b>{documento.cliente.nombre}</b><br/>' \
                      f'{documento.cliente.direccion}<br/>' \
                      f'{documento.cliente.codigo_postal} - {documento.cliente.ciudad}'
        elements.append(Paragraph(cliente_info, style_normal))
        elements.append(Spacer(1, 0.8*cm))
        
        # Líneas
        lineas_data = [[
            Paragraph('<b>Producto</b>', style_normal),
            Paragraph('<b>Cantidad</b>', style_normal),
            Paragraph('<b>Precio</b>', style_normal),
            Paragraph('<b>Total</b>', style_normal)
        ]]
        
        for linea in documento.lineas:
            lineas_data.append([
                Paragraph(linea.producto.nombre if linea.producto else linea.descripcion, style_normal),
                f'{linea.cantidad:.0f}',
                f'{linea.precio_unitario:.2f} €',
                f'{linea.importe:.2f} €'
            ])
        
        lineas_table = Table(lineas_data, colWidths=[9*cm, 2*cm, 3*cm, 3*cm])
        lineas_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), color),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
            ('PADDING', (0, 0), (-1, -1), 8),
        ]))
        
        elements.append(lineas_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Total
        elements.append(Paragraph(f'<b>TOTAL: {documento.total:.2f} €</b>', style_heading))
        
        if hasattr(documento, 'notas') and documento.notas:
            elements.append(Spacer(1, 0.5*cm))
            elements.append(Paragraph(documento.notas, style_normal))
        
        doc.build(elements)
        buffer.seek(0)
        return buffer
    
    @staticmethod
    def _generar_documento_compra(documento, tipo, color):
        """Método genérico para documentos de compra (proveedor en lugar de cliente)"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4,
                                rightMargin=2*cm, leftMargin=2*cm,
                                topMargin=2*cm, bottomMargin=2*cm)
        
        elements = []
        styles = getSampleStyleSheet()
        
        style_title = ParagraphStyle(
            'Title', parent=styles['Heading1'], fontSize=24,
            textColor=color, fontName='Helvetica-Bold'
        )
        style_heading = ParagraphStyle(
            'Heading', parent=styles['Heading2'], fontSize=12,
            textColor=colors.HexColor('#34495e'), fontName='Helvetica-Bold'
        )
        style_normal = ParagraphStyle(
            'Normal', parent=styles['Normal'], fontSize=10,
            textColor=colors.HexColor('#2c3e50')
        )
        
        # Obtener configuración del sistema
        config_sistema = PDFService._obtener_configuracion()
        
        # Encabezado
        header_data = [
            [Paragraph(f'<b>{config_sistema.nombre_empresa}</b>', style_heading),
             Paragraph(f'<b>{tipo} {documento.numero}</b>', style_title)],
            [Paragraph(f'{Config.EMPRESA_DIRECCION}<br/>{Config.EMPRESA_CP} - {Config.EMPRESA_CIUDAD}', style_normal),
             Paragraph(f'<b>Fecha:</b> {documento.fecha.strftime("%d/%m/%Y")}<br/>'
                      f'<b>Estado:</b> {documento.estado.upper()}', style_normal)]
        ]
        
        header_table = Table(header_data, colWidths=[9*cm, 8*cm])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('BACKGROUND', (1, 0), (1, 0), color),
            ('TEXTCOLOR', (1, 0), (1, 0), colors.white),
            ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
            ('PADDING', (0, 0), (-1, -1), 12),
        ]))
        
        elements.append(header_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Proveedor
        elements.append(Paragraph('<b>PROVEEDOR</b>', style_heading))
        proveedor_info = f'<b>{documento.proveedor.nombre}</b><br/>' \
                        f'{documento.proveedor.direccion}<br/>' \
                        f'{documento.proveedor.codigo_postal} - {documento.proveedor.ciudad}'
        elements.append(Paragraph(proveedor_info, style_normal))
        elements.append(Spacer(1, 0.8*cm))
        
        # Líneas
        lineas_data = [[
            Paragraph('<b>Producto</b>', style_normal),
            Paragraph('<b>Cantidad</b>', style_normal),
            Paragraph('<b>Precio</b>', style_normal),
            Paragraph('<b>Total</b>', style_normal)
        ]]
        
        for linea in documento.lineas:
            lineas_data.append([
                Paragraph(linea.producto.nombre if linea.producto else linea.descripcion, style_normal),
                f'{linea.cantidad:.0f}',
                f'{linea.precio_unitario:.2f} €',
                f'{linea.importe:.2f} €'
            ])
        
        lineas_table = Table(lineas_data, colWidths=[9*cm, 2*cm, 3*cm, 3*cm])
        lineas_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), color),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fff3e0')]),
            ('PADDING', (0, 0), (-1, -1), 8),
        ]))
        
        elements.append(lineas_table)
        elements.append(Spacer(1, 0.5*cm))
        
        # Total
        elements.append(Paragraph(f'<b>TOTAL: {documento.total:.2f} €</b>', style_heading))
        
        if hasattr(documento, 'notas') and documento.notas:
            elements.append(Spacer(1, 0.5*cm))
            elements.append(Paragraph(documento.notas, style_normal))
        
        doc.build(elements)
        buffer.seek(0)
        return buffer
