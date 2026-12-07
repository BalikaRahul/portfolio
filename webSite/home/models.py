from django.db import models


class HomeProfile(models.Model):
    id = models.AutoField(primary_key=True)
    status_badge = models.CharField(max_length=250)
    greeting = models.CharField(max_length=100, default="Hello, I'm")
    full_name = models.CharField(max_length=250)
    role_prefix = models.CharField(max_length=150)
    role_highlight = models.CharField(max_length=150)
    bio_paragraph_1 = models.TextField(max_length=2500)
    bio_paragraph_2 = models.TextField(max_length=2500, blank=True)
    github_url = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    avatar_image = models.ImageField(upload_to='photos/profile', blank=True, null=True)
    floating_badge = models.CharField(max_length=150, blank=True, default='⚡ Python & Django')

    class Meta:
        verbose_name = 'Home Profile'
        verbose_name_plural = 'Home Profiles'

    def __str__(self):
        return f"{self.full_name} - {self.role_prefix} {self.role_highlight}"


class HomeStat(models.Model):
    SOURCE_CHOICES = [
        ('projects_count', 'Projects Row Count'),
        ('certifications_count', 'Certifications Row Count'),
        ('skills_count', 'Skills Row Count'),
        ('education_cgpa', 'Education CGPA'),
        ('education_grad_year', 'Education Graduation Year'),
        ('manual', 'Manual Value'),
    ]

    id = models.AutoField(primary_key=True)
    source = models.CharField(
        max_length=30,
        choices=SOURCE_CHOICES,
        default='manual',
    )
    number = models.CharField(
        max_length=50,
        blank=True,
        help_text='Used only when Source is set to Manual Value.',
    )
    label = models.CharField(max_length=150)

    class Meta:
        verbose_name = 'Home Stat'
        verbose_name_plural = 'Home Stats'

    def get_value(self):
        from projects.models import Projects
        from aboutme.models import Certifications, Education, Skills

        if self.source == 'projects_count':
            return Projects.objects.count()
        if self.source == 'certifications_count':
            return Certifications.objects.count()
        if self.source == 'skills_count':
            return Skills.objects.count()
        if self.source == 'education_cgpa':
            edu = Education.objects.order_by('-year_of_pass').first()
            return edu.cgpa if edu else self.number
        if self.source == 'education_grad_year':
            edu = Education.objects.order_by('-year_of_pass').first()
            return edu.year_of_pass if edu else self.number
        return self.number

    def __str__(self):
        return f"{self.get_value()} - {self.label}"


class Specialty(models.Model):
    id = models.AutoField(primary_key=True)
    icon = models.CharField(max_length=20, blank=True, default='💻')
    title = models.CharField(max_length=250)
    desc = models.TextField(max_length=1000)

    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'

    def __str__(self):
        return self.title
