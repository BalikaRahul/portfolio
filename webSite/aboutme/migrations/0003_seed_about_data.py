from django.db import migrations


def seed_about_data(apps, schema_editor):
    Shortdesc = apps.get_model('aboutme', 'Shortdesc')
    Longdesc = apps.get_model('aboutme', 'Longdesc')
    CoreValue = apps.get_model('aboutme', 'CoreValue')
    Education = apps.get_model('aboutme', 'Education')
    QuickHighlight = apps.get_model('aboutme', 'QuickHighlight')
    Certifications = apps.get_model('aboutme', 'Certifications')

    if not Shortdesc.objects.exists():
        Shortdesc.objects.create(
            desc='A closer look at my academic foundation, engineering background, and technical journey.'
        )

    if not Longdesc.objects.exists():
        Longdesc.objects.bulk_create([
            Longdesc(
                desc=(
                    'I am a Computer Science Engineering graduate from Saveetha School of '
                    'Engineering (SIMATS), dedicated to building responsive, scalable, and '
                    'intelligent software systems.'
                )
            ),
            Longdesc(
                desc=(
                    'My passion for technology centers around Python-based full-stack architectures. '
                    'I specialize in designing and delivering complete web platforms—ranging from '
                    'production-grade e-commerce applications with payment gateway integration '
                    'rendered directly with Django Templates (DTL), to RESTful APIs and machine '
                    'learning classification models. I focus on clean code, secure authentication, '
                    'normalized databases, and scalable user-friendly software.'
                )
            ),
            Longdesc(
                desc=(
                    'I am a continuous learner who adapts rapidly to emerging frameworks, libraries, '
                    'and engineering methodologies. I value clear communication, rigorous '
                    'problem-solving, and collaborating within teams to turn concepts into '
                    'high-impact products.'
                )
            ),
        ])

    if not CoreValue.objects.exists():
        CoreValue.objects.bulk_create([
            CoreValue(
                title='Clean Architecture',
                desc='Writing modular, readable, and maintainable code adhering to best practices.',
            ),
            CoreValue(
                title='API & DB Optimization',
                desc='Engineering performant REST endpoints and normalized relational schemas.',
            ),
            CoreValue(
                title='Continuous Growth',
                desc='Constantly upskilling across modern web, data, and cloud tooling.',
            ),
            CoreValue(
                title='User-Centric Design',
                desc='Ensuring responsive, accessible, and intuitive end-user experiences.',
            ),
        ])

    if not Education.objects.exists():
        Education.objects.create(
            institute='Saveetha School of Engineering, SIMATS University',
            course_name='B.Tech in Computer Science Engineering',
            standard='B.Tech',
            deparment_or_group='Computer Science Engineering',
            cgpa=7.9,
            start_year=2022,
            year_of_pass=2026,
        )

    if not QuickHighlight.objects.exists():
        QuickHighlight.objects.bulk_create([
            QuickHighlight(
                icon='📍',
                label='Location:',
                value='Chennai, Tamil Nadu, India',
            ),
            QuickHighlight(
                icon='🎯',
                label='Current Status:',
                value='Open for Full-Time & Internship Roles',
            ),
            QuickHighlight(
                icon='📧',
                label='Primary Email:',
                value='rahulbalika88@gmail.com',
            ),
            QuickHighlight(
                icon='🐙',
                label='GitHub:',
                value='github.com/BalikaRahul',
                url='https://github.com/BalikaRahul',
            ),
            QuickHighlight(
                icon='💼',
                label='Roles Targeted:',
                value='Full Stack Python Developer, Backend Engineer, Software Engineer',
            ),
        ])

    if not Certifications.objects.exists():
        Certifications.objects.bulk_create([
            Certifications(
                certificate_name='MySQL Certified Professional',
                provider='Oracle',
                icon='🗄️',
                desc=(
                    'Comprehensive certification validating skills in relational database '
                    'architecture, complex SQL querying, indexing, data normalization, and '
                    'database administration.'
                ),
            ),
            Certifications(
                certificate_name='Internet of Things (IoT)',
                provider='NPTEL',
                icon='📡',
                desc=(
                    'Certified in IoT fundamentals, sensor interfacing, microcontroller '
                    'architecture, wireless communications, edge computing, and real-time '
                    'device control.'
                ),
            ),
            Certifications(
                certificate_name='Technical English',
                provider='NPTEL',
                icon='📝',
                desc=(
                    'Specialized training in technical writing, effective workplace '
                    'communication, project documentation, presentation skills, and '
                    'professional collaboration.'
                ),
            ),
        ])


def unseed_about_data(apps, schema_editor):
    for model_name in ('Shortdesc', 'Longdesc', 'CoreValue', 'Education', 'QuickHighlight', 'Certifications'):
        apps.get_model('aboutme', model_name).objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('aboutme', '0002_corevalue_quickhighlight_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_about_data, reverse_code=unseed_about_data),
    ]
