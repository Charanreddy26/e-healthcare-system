from django.db import models
class DemoCase(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    signal_a = models.FloatField()
    signal_b = models.FloatField()
    signal_c = models.FloatField()
    score = models.FloatField()
    label = models.CharField(max_length=20)
    class Meta:
        ordering = ['-created', '-pk']
