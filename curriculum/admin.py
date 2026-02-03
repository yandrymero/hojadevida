# curriculum/admin.py
from django.contrib import admin
from .models import (
    DatosPersonales,
    ExperienciaLaboral,
    Reconocimientos,
    CursosRealizados,
    ProductosAcademicos,
    ProductosLaborales,
    VentaGarage
)

@admin.register(DatosPersonales)
class DatosPersonalesAdmin(admin.ModelAdmin):
    list_display = ('idperfil', 'nombres', 'apellidos', 'numerocedula', 'perfilactivo')
    list_filter = ('perfilactivo', 'sexo')
    search_fields = ('nombres', 'apellidos', 'numerocedula')

@admin.register(ExperienciaLaboral)
class ExperienciaLaboralAdmin(admin.ModelAdmin):
    list_display = ('idexperiencialaboral', 'cargodesempenado', 'nombrempresa', 'fechainiciogestion', 'activarparaqueseveaenfront')
    list_filter = ('activarparaqueseveaenfront', 'fechainiciogestion')
    search_fields = ('cargodesempenado', 'nombrempresa')

@admin.register(Reconocimientos)
class ReconocimientosAdmin(admin.ModelAdmin):
    list_display = ('idreconocimiento', 'tiporeconocimiento', 'fechareconocimiento', 'activarparaqueseveaenfront')
    list_filter = ('tiporeconocimiento', 'activarparaqueseveaenfront')
    search_fields = ('descripcionreconocimiento',)

@admin.register(CursosRealizados)
class CursosRealizadosAdmin(admin.ModelAdmin):
    list_display = ('idcursorealizado', 'nombrecurso', 'fechainicio', 'totalhoras', 'activarparaqueseveaenfront')
    list_filter = ('activarparaqueseveaenfront', 'fechainicio')
    search_fields = ('nombrecurso', 'entidadpatrocinadora')

@admin.register(ProductosAcademicos)
class ProductosAcademicosAdmin(admin.ModelAdmin):
    list_display = ('idproductoacademico', 'nombrerecurso', 'clasificador', 'link_preview', 'activarparaqueseveaenfront')
    list_filter = ('activarparaqueseveaenfront', 'clasificador')
    search_fields = ('nombrerecurso', 'clasificador', 'descripcion')
    fieldsets = (
        ('Información General', {
            'fields': ('idperfilconqueestaactivo', 'nombrerecurso', 'clasificador')
        }),
        ('Detalles', {
            'fields': ('descripcion', 'link', 'archivo')
        }),
        ('Configuración', {
            'fields': ('activarparaqueseveaenfront', 'fecha_registro')
        }),
    )
    
    def link_preview(self, obj):
        if obj.link:
            return f'<a href="{obj.link}" target="_blank">Ver en línea ↗</a>'
        return '-'
    link_preview.allow_tags = True
    link_preview.short_description = 'Enlace'

@admin.register(ProductosLaborales)
class ProductosLaboralesAdmin(admin.ModelAdmin):
    list_display = ('idproductoslaborales', 'nombreproducto', 'fechaproducto', 'link_preview', 'activarparaqueseveaenfront')
    list_filter = ('activarparaqueseveaenfront', 'fechaproducto')
    search_fields = ('nombreproducto', 'descripcion')
    fieldsets = (
        ('Información General', {
            'fields': ('idperfilconqueestaactivo', 'nombreproducto', 'fechaproducto')
        }),
        ('Detalles', {
            'fields': ('descripcion', 'link', 'archivo')
        }),
        ('Configuración', {
            'fields': ('activarparaqueseveaenfront',)
        }),
    )
    
    def link_preview(self, obj):
        if obj.link:
            return f'<a href="{obj.link}" target="_blank">Ver proyecto ↗</a>'
        return '-'
    link_preview.allow_tags = True
    link_preview.short_description = 'Proyecto'

@admin.register(VentaGarage)
class VentaGarageAdmin(admin.ModelAdmin):
    list_display = ('idventagarage', 'nombreproducto', 'estadoproducto', 'valordelbien', 'activarparaqueseveaenfront')
    list_filter = ('estadoproducto', 'activarparaqueseveaenfront')
    search_fields = ('nombreproducto',)