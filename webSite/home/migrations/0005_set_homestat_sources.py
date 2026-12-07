from django.db import migrations


def set_homestat_sources(apps, schema_editor):
    HomeStat = apps.get_model('home', 'HomeStat')
    label_to_source = {
        'Key Projects Built': 'projects_count',
        'Industry Certifications': 'certifications_count',
        'CGPA (B.Tech CSE)': 'education_cgpa',
        'Graduation Year': 'education_grad_year',
    }
    for stat in HomeStat.objects.all():
        source = label_to_source.get(stat.label)
        if source:
            stat.source = source
            stat.save(update_fields=['source'])


def reset_homestat_sources(apps, schema_editor):
    HomeStat = apps.get_model('home', 'HomeStat')
    HomeStat.objects.all().update(source='manual')


class Migration(migrations.Migration):

    dependencies = [
        ('home', '0004_homestat_source_alter_homestat_number'),
    ]

    operations = [
        migrations.RunPython(set_homestat_sources, reverse_code=reset_homestat_sources),
    ]
