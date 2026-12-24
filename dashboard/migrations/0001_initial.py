from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='DemoCase', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('created', models.DateTimeField(auto_now_add=True)),
        ('signal_a', models.FloatField()),
        ('signal_b', models.FloatField()),
        ('signal_c', models.FloatField()),
        ('score', models.FloatField()),
        ('label', models.CharField(max_length=20)),
    ], options={'ordering': ['-created', '-pk']})]
