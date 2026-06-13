from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=120)
    short_description = models.CharField(max_length=255)
    full_description = models.TextField()
    icon_class = models.CharField(max_length=80, help_text="Bootstrap icon class e.g. bi-cpu")
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Product(models.Model):
    BRAND_CHOICES = [
        ('krones', 'Krones'),
        ('khs', 'KHS'),
        ('festo', 'FESTO'),
        ('regina', 'Regina'),
        ('other', 'Other'),
    ]
    CATEGORY_CHOICES = [
        ('spare_parts', 'Spare Parts'),
        ('pneumatics', 'Pneumatics'),
        ('drives', 'Drive Technology'),
        ('sensors', 'Sensors & Instrumentation'),
        ('ppe', 'PPE & Safety'),
        ('conveyor', 'Conveyor Components'),
    ]

    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=20, choices=BRAND_CHOICES)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    part_number = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['brand', 'name']

    def __str__(self):
        return f"{self.get_brand_display()} — {self.name}"


class Project(models.Model):
    title = models.CharField(max_length=200)
    client = models.CharField(max_length=150)
    location = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    summary = models.TextField()
    services_provided = models.TextField(help_text="Comma-separated list of services")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-year']

    def __str__(self):
        return f"{self.title} — {self.client} ({self.year})"

    def services_list(self):
        return [s.strip() for s in self.services_provided.split(',')]


class ContactInquiry(models.Model):
    SUBJECT_CHOICES = [
        ('automation', 'Industrial Automation'),
        ('spare_parts', 'Spare Parts / Procurement'),
        ('plc', 'PLC Programming'),
        ('robots', 'Industrial Robots'),
        ('maintenance', 'Maintenance Contract'),
        ('general', 'General Enquiry'),
    ]

    name = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=30, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Contact Inquiries'

    def __str__(self):
        return f"{self.name} ({self.company}) — {self.get_subject_display()}"
