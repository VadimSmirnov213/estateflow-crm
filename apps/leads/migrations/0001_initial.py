from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Lead',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='создано')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='обновлено')),
                ('name', models.CharField(max_length=255, verbose_name='имя')),
                ('phone', models.CharField(max_length=32, verbose_name='телефон')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='email')),
                ('source', models.CharField(blank=True, max_length=128, verbose_name='источник')),
                ('notes', models.TextField(blank=True, verbose_name='заметки')),
            ],
            options={
                'verbose_name': 'лид',
                'verbose_name_plural': 'лиды',
                'ordering': ['-created_at'],
            },
        ),
    ]
