# Generated manually for demo data

from django.db import migrations


def seed_projects(apps, schema_editor):
    Project = apps.get_model('main', 'Project')
    if Project.objects.exists():
        return
    Project.objects.create(
        name='ЖК Skyline Residence',
        status='sale',
        description=(
            'Бизнес-класс в центре: панорамное остекление, двухуровневый паркинг, '
            'закрытый двор и развитая инфраструктура для семьи.'
        ),
        image_url='https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=1300&q=80',
        stat_1='28 этажей',
        stat_2='312 квартир',
        stat_3='2027 сдача',
        sort_order=0,
        is_published=True,
        is_featured=True,
    )
    Project.objects.create(
        name='ЖК River Park',
        status='build',
        description=(
            'Комплекс у набережной: просторные лобби, детские площадки, '
            'прогулочные зоны и видовые квартиры.'
        ),
        image_url='https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=1300&q=80',
        stat_1='22 этажа',
        stat_2='210 квартир',
        stat_3='2026 сдача',
        sort_order=1,
        is_published=True,
        is_featured=False,
    )
    Project.objects.create(
        name='БЦ Solaris Plaza',
        status='done',
        description=(
            'Готовый офисный центр с сервисом премиум-класса, коворкингом '
            'и удобной транспортной доступностью.'
        ),
        image_url='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1300&q=80',
        stat_1='18 этажей',
        stat_2='45 000 м²',
        stat_3='сдан',
        sort_order=2,
        is_published=True,
        is_featured=False,
    )


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0002_project'),
    ]

    operations = [
        migrations.RunPython(seed_projects, noop_reverse),
    ]
