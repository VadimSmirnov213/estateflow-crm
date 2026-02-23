from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Property',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='создано')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='обновлено')),
                ('title', models.CharField(max_length=255, verbose_name='название')),
                ('property_type', models.CharField(choices=[('apartment', 'Квартира'), ('house', 'Дом')], default='apartment', max_length=32, verbose_name='тип')),
                ('address', models.CharField(max_length=512, verbose_name='адрес')),
                ('price', models.DecimalField(blank=True, decimal_places=2, max_digits=14, null=True, verbose_name='цена')),
                ('area_sqm', models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True, verbose_name='площадь, м²')),
                ('notes', models.TextField(blank=True, verbose_name='заметки')),
                ('is_active', models.BooleanField(default=True, verbose_name='в работе')),
            ],
            options={
                'verbose_name': 'объект',
                'verbose_name_plural': 'объекты',
                'ordering': ['-created_at'],
            },
        ),
    ]
