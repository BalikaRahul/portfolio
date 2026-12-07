from django.db import migrations


def seed_home_data(apps, schema_editor):
    HomeProfile = apps.get_model('home', 'HomeProfile')
    CoreTechStack = apps.get_model('home', 'CoreTechStack')
    HomeStat = apps.get_model('home', 'HomeStat')
    Specialty = apps.get_model('home', 'Specialty')

    if not HomeProfile.objects.exists():
        HomeProfile.objects.create(
            status_badge='Open for Full-Time & Internship Opportunities',
            greeting="Hello, I'm",
            full_name='Rahul Balika',
            role_prefix='Full Stack',
            role_highlight='Python Developer',
            bio_paragraph_1=(
                'Computer Science Engineering graduate passionate about designing, '
                'developing, and deploying robust, scalable web applications and '
                'intelligent data-driven solutions.'
            ),
            bio_paragraph_2=(
                'Experienced across the full development stack—from engineering '
                'full-stack platforms and payment gateways using Python, Django, and '
                'Django Templates (DTL), to reactive frontends with modern JavaScript, '
                'React, and MySQL.'
            ),
            github_url='https://github.com/BalikaRahul',
            email='rahulbalika88@gmail.com',
            floating_badge='⚡ Python & Django',
        )

    if not CoreTechStack.objects.exists():
        CoreTechStack.objects.bulk_create([
            CoreTechStack(name='Python'),
            CoreTechStack(name='Django'),
            CoreTechStack(name='Django Templates (DTL)'),
            CoreTechStack(name='Payment Integration'),
            CoreTechStack(name='React'),
            CoreTechStack(name='MySQL'),
            CoreTechStack(name='REST APIs'),
            CoreTechStack(name='Git'),
        ])

    if not HomeStat.objects.exists():
        HomeStat.objects.bulk_create([
            HomeStat(number='6+', label='Key Projects Built'),
            HomeStat(number='3', label='Industry Certifications'),
            HomeStat(number='7.9', label='CGPA (B.Tech CSE)'),
            HomeStat(number='2026', label='Graduation Year'),
        ])

    if not Specialty.objects.exists():
        Specialty.objects.bulk_create([
            Specialty(
                icon='💻',
                title='Full Stack Web Development',
                desc=(
                    'Architecting responsive, high-performing websites and web applications '
                    'with server-side rendered Django Templates (DTL), React, modern '
                    'JavaScript, and clean HTML5/CSS3.'
                ),
            ),
            Specialty(
                icon='⚙️',
                title='Backend & API Engineering',
                desc=(
                    'Designing clean RESTful APIs and server-side business logic using '
                    'Python, Django, and FastAPI, prioritizing modularity, payment gateway '
                    'integration, and security.'
                ),
            ),
            Specialty(
                icon='🗄️',
                title='Database & Data Solutions',
                desc=(
                    'Modeling relational database structures, writing optimized MySQL '
                    'queries, managing data integrity, and integrating analytical tools '
                    'like Power BI and n8n workflows.'
                ),
            ),
        ])


def unseed_home_data(apps, schema_editor):
    for model_name in ('HomeProfile', 'CoreTechStack', 'HomeStat', 'Specialty'):
        apps.get_model('home', model_name).objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('home', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_home_data, reverse_code=unseed_home_data),
    ]
