from django.db import models

class Hall(models.Model):
    number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    theme = models.CharField(max_length=150)

class Exhibit(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    creation_year = models.IntegerField(null=True, blank=True)
    technique = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    hall = models.ForeignKey(Hall, on_delete=models.PROTECT)

class Exhibition(models.Model):
    title = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    exhibits = models.ManyToManyField(Exhibit, blank=True)

class Tour(models.Model):
    exhibition = models.ForeignKey(Exhibition, on_delete=models.CASCADE)
    tour_date = models.DateField()
    tour_time = models.TimeField()
    guide = models.CharField(max_length=150)
    group_name = models.CharField(max_length=100)
