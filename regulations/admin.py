"""
Wagtail Admin customization untuk models regulasi.
"""

from wagtail.admin.modeladmin import ModelAdmin
from wagtail.admin.modeladmin.options import modeladmin_register
from wagtail.admin.panels import ModelAdminGroup
from .models import PeraturanPage, PengumumanPage


class PeraturanPageModelAdmin(ModelAdmin):
    """Admin untuk PeraturanPage"""
    model = PeraturanPage
    menu_label = 'Peraturan'
    menu_icon = 'document'
    add_to_settings_menu = False
    exclude_from_explorer = False
    list_display = ('title', 'nomor_peraturan', 'departemen', 'status', 'tanggal_peraturan')
    list_filter = ('status', 'departemen', 'tanggal_peraturan')
    search_fields = ('title', 'nomor_peraturan', 'isi_peraturan')
    ordering = ('-tanggal_peraturan',)


class PengumumanPageModelAdmin(ModelAdmin):
    """Admin untuk PengumumanPage"""
    model = PengumumanPage
    menu_label = 'Pengumuman'
    menu_icon = 'bell'
    add_to_settings_menu = False
    exclude_from_explorer = False
    list_display = ('title', 'status', 'tanggal_pengumuman')
    list_filter = ('status', 'tanggal_pengumuman')
    search_fields = ('title', 'ringkasan')
    ordering = ('-tanggal_pengumuman',)


class RegulationModelAdminGroup(ModelAdminGroup):
    """Group admin untuk semua regulasi"""
    menu_label = 'Manajemen Konten'
    menu_icon = 'folder-open-inverse'
    items = (PeraturanPageModelAdmin, PengumumanPageModelAdmin)


modeladmin_register(RegulationModelAdminGroup)
