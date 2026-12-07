from django.db import models


class Shortdesc(models.Model):
    id = models.AutoField(primary_key=True)
    desc = models.TextField(max_length=2500)

    class Meta:
        verbose_name = 'Short Description'
        verbose_name_plural = 'Short Descriptions'

    def __str__(self):
        return self.desc[:60]


class Longdesc(models.Model):
    id = models.AutoField(primary_key=True)
    desc = models.TextField(max_length=2500)

    class Meta:
        verbose_name = 'Long Description'
        verbose_name_plural = 'Long Descriptions'

    def __str__(self):
        return self.desc[:60]


class CoreValue(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=250)
    desc = models.TextField(max_length=500)

    class Meta:
        verbose_name = 'Core Value'
        verbose_name_plural = 'Core Values'

    def __str__(self):
        return self.title


class QuickHighlight(models.Model):
    id = models.AutoField(primary_key=True)
    icon = models.CharField(max_length=20, blank=True)
    label = models.CharField(max_length=150)
    value = models.CharField(max_length=500)
    url = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Quick Highlight'
        verbose_name_plural = 'Quick Highlights'

    def __str__(self):
        return f"{self.label} {self.value}"


class Certifications(models.Model):
    id = models.AutoField(primary_key=True)
    certificate_name = models.CharField(max_length=250)
    provider = models.CharField(max_length=250, blank=False)
    icon = models.CharField(max_length=20, blank=True, default='📜')
    images = models.ImageField(upload_to='photos/products', blank=True, null=True)
    desc = models.TextField(max_length=500)
    link = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Certification'
        verbose_name_plural = 'Certifications'

    def __str__(self):
        return self.certificate_name


class Skills(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('core', 'Core'),
        ('advanced', 'Advanced'),
    ]
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='beginner'
    )

    class Meta:
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'

    def __str__(self):
        return f"{self.name} - {self.level}"


class Education(models.Model):
    id = models.AutoField(primary_key=True)
    institute = models.CharField(max_length=500)
    course_name = models.CharField(max_length=250, blank=True)
    standard = models.CharField(max_length=250)
    deparment_or_group = models.CharField(max_length=250)
    cgpa = models.FloatField(blank=False)
    start_year = models.IntegerField(blank=True, null=True)
    year_of_pass = models.IntegerField(blank=False)

    class Meta:
        verbose_name = 'Education'
        verbose_name_plural = 'Education'

    def __str__(self):
        return self.course_name or self.standard
