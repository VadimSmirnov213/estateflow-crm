import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('leads', '0001_initial'),
        ('properties', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Deal',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='создано')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='обновлено')),
                ('status', models.CharField(choices=[('view', 'Просмотр'), ('appointment', 'Назначен'), ('deal', 'Сделка')], default='view', max_length=32, verbose_name='статус')),
                ('notes', models.TextField(blank=True, verbose_name='заметки')),
                ('lead', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='deals', to='leads.lead', verbose_name='лид')),
                ('property', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='deals', to='properties.property', verbose_name='объект')),
            ],
            options={
                'verbose_name': 'привязка лид–объект',
                'verbose_name_plural': 'привязки лид–объект',
                'ordering': ['-updated_at'],
                'unique_together': {('lead', 'property')},
            },
        ),
    ]
