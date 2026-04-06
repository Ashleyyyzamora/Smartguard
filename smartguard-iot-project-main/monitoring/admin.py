from django.contrib import admin
from .models import Building, Sensor, EnergyReading, Anomaly

admin.site.register(Building)
admin.site.register(Sensor)
admin.site.register(EnergyReading)
admin.site.register(Anomaly)