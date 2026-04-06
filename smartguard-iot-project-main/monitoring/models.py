from django.db import models
from django.utils import timezone

class Building(models.Model):
    # Added building_type to answer: "How does anomaly detection vary across different building types?"
    BUILDING_TYPES = [
        ('Residential', 'Residential Home'),
        ('School', 'School/Campus'),
        ('Commercial', 'Small Business/Commercial'),
    ]
    name = models.CharField(max_length=100)
    building_type = models.CharField(max_length=50, choices=BUILDING_TYPES)
    address = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.building_type})"

class Sensor(models.Model):
    # Added appliance_type to answer: "Which appliances contribute the highest energy spikes?"
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='sensors')
    appliance_type = models.CharField(max_length=100, help_text="e.g., HVAC, Refrigerator, Server Rack")
    is_active = models.BooleanField(default=True)
    installed_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Sensor on {self.appliance_type} in {self.building.name}"

class EnergyReading(models.Model):
    # Added power_factor to answer: "Is there a correlation between power factor degradation and fault occurrence?"
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='readings')
    timestamp = models.DateTimeField(default=timezone.now)
    voltage = models.DecimalField(max_digits=6, decimal_places=2, help_text="Volts")
    current = models.DecimalField(max_digits=6, decimal_places=2, help_text="Amps")
    power_factor = models.DecimalField(max_digits=3, decimal_places=2, help_text="Value between 0.00 and 1.00")

    def __str__(self):
        return f"Reading for {self.sensor} at {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

class Anomaly(models.Model):
    # Added anomaly_type and alert_sent_at to answer the questions about Faults and Alerts
    ANOMALY_TYPES = [
        ('Spike', 'Sudden Spike'),
        ('Overload', 'Prolonged Overloading'),
        ('Fault', 'Electrical Fault'),
    ]
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='anomalies')
    timestamp = models.DateTimeField(default=timezone.now)
    anomaly_type = models.CharField(max_length=50, choices=ANOMALY_TYPES)
    description = models.TextField()
    alert_sent_at = models.DateTimeField(blank=True, null=True, help_text="When was the user warned?")

    class Meta:
        verbose_name_plural = "Anomalies"

    def __str__(self):
        return f"{self.anomaly_type} detected on {self.sensor}"