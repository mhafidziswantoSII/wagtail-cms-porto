"""
Models untuk manajemen peraturan dan pengumuman pemerintah.
Menggunakan Wagtail Page model sebagai base untuk content management.
"""

from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail.contrib.table_block.blocks import TableBlock
from wagtail.blocks import (
    CharBlock,
    TextBlock,
    StructBlock,
    StreamBlock,
    RichTextBlock,
    ImageChooserBlock,
    ChoiceBlock,
)
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.search import index


class PeraturanPage(Page):
    """
    Model untuk mengelola peraturan/regulasi pemerintah.
    Setiap peraturan adalah halaman di Wagtail dengan workflow approval.
    """
    
    # Basic Information
    nomor_peraturan = models.CharField(
        max_length=100,
        help_text="Nomor peraturan (misal: PP No. 21 Tahun 2021)"
    )
    tanggal_peraturan = models.DateField(
        help_text="Tanggal efektif peraturan"
    )
    departemen = models.CharField(
        max_length=100,
        help_text="Departemen/Kementerian penerbit"
    )
    
    # Content
    ringkasan = models.TextField(
        blank=True,
        help_text="Ringkasan singkat peraturan (opsional)"
    )
    isi_peraturan = RichTextField(
        help_text="Isi lengkap peraturan dengan format"
    )
    
    # Workflow Status
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('review', 'Menunggu Review'),
        ('approved', 'Disetujui'),
        ('published', 'Dipublikasikan'),
        ('rejected', 'Ditolak'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        help_text="Status workflow peraturan"
    )
    
    # Metadata
    reviewer_notes = models.TextField(
        blank=True,
        help_text="Catatan dari reviewer (jika ada)"
    )
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Tanggal publikasi"
    )
    
    # Admin Panels Configuration
    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel('nomor_peraturan'),
                FieldPanel('tanggal_peraturan'),
                FieldPanel('departemen'),
            ],
            heading="Informasi Peraturan"
        ),
        MultiFieldPanel(
            [
                FieldPanel('ringkasan'),
                FieldPanel('isi_peraturan'),
            ],
            heading="Konten"
        ),
    ]
    
    promote_panels = Page.promote_panels + [
        MultiFieldPanel(
            [
                FieldPanel('status'),
                FieldPanel('reviewer_notes'),
            ],
            heading="Workflow & Review"
        ),
    ]
    
    settings_panels = Page.settings_panels + [
        MultiFieldPanel(
            [
                FieldPanel('created_date', read_only=True),
                FieldPanel('updated_date', read_only=True),
                FieldPanel('published_date', read_only=True),
            ],
            heading="Tanggal"
        ),
    ]
    
    # Search Index Configuration
    search_fields = Page.search_fields + [
        index.SearchField('nomor_peraturan', boost=2),
        index.SearchField('departemen'),
        index.SearchField('isi_peraturan'),
        index.FilterField('status'),
        index.FilterField('tanggal_peraturan'),
    ]
    
    # Show in list
    class Meta:
        verbose_name = "Peraturan"
        verbose_name_plural = "Peraturan"
    
    def __str__(self):
        return f"{self.nomor_peraturan} - {self.title}"
    
    def get_status_display_color(self):
        """Helper untuk menampilkan warna status di admin"""
        status_colors = {
            'draft': '#FFA500',      # Orange
            'review': '#FFC0CB',     # Pink
            'approved': '#90EE90',   # Light Green
            'published': '#008000',  # Green
            'rejected': '#FF0000',   # Red
        }
        return status_colors.get(self.status, '#CCCCCC')


class PengumumanPage(Page):
    """
    Model untuk mengelola pengumuman pemerintah.
    Mendukung konten multimedia dengan StreamField.
    """
    
    # Basic Information
    tanggal_pengumuman = models.DateField(
        help_text="Tanggal pengumuman"
    )
    ringkasan = models.TextField(
        help_text="Ringkasan pengumuman (ditampilkan di listing)"
    )
    
    # Workflow Status
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('review', 'Menunggu Review'),
        ('approved', 'Disetujui'),
        ('published', 'Dipublikasikan'),
        ('rejected', 'Ditolak'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        help_text="Status workflow pengumuman"
    )
    
    # Metadata
    reviewer_notes = models.TextField(
        blank=True,
        help_text="Catatan dari reviewer"
    )
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(
        null=True,
        blank=True
    )
    
    # Admin Panels
    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel('tanggal_pengumuman'),
                FieldPanel('ringkasan'),
            ],
            heading="Informasi Pengumuman"
        ),
    ]
    
    promote_panels = Page.promote_panels + [
        MultiFieldPanel(
            [
                FieldPanel('status'),
                FieldPanel('reviewer_notes'),
            ],
            heading="Workflow & Review"
        ),
    ]
    
    settings_panels = Page.settings_panels + [
        MultiFieldPanel(
            [
                FieldPanel('created_date', read_only=True),
                FieldPanel('updated_date', read_only=True),
                FieldPanel('published_date', read_only=True),
            ],
            heading="Tanggal"
        ),
    ]
    
    # Search Index
    search_fields = Page.search_fields + [
        index.SearchField('ringkasan', boost=2),
        index.FilterField('status'),
        index.FilterField('tanggal_pengumuman'),
    ]
    
    class Meta:
        verbose_name = "Pengumuman"
        verbose_name_plural = "Pengumuman"
    
    def __str__(self):
        return f"{self.title} ({self.tanggal_pengumuman})"
