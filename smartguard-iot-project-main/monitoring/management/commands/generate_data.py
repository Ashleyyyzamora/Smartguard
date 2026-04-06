import random
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from monitoring.models import Building, Sensor, EnergyReading, Anomaly

class Command(BaseCommand):
    help = 'Generates random simulated IoT data for SmartGuard'

    def handle(self, *args, **kwargs):
        self.stdout.write("Deleting old data...")
        Building.objects.all().delete() # Clears out old test data so we start fresh

        self.stdout.write("Generating Buildings...")
        buildings_data = [
            ("Alpha Residential", "Residential"),
            ("Beta Tech Campus", "School"),
            ("Gamma Commercial Plaza", "Commercial")
        ]
        buildings = []
        for name, b_type in buildings_data:
            buildings.append(Building.objects.create(name=name, building_type=b_type))

        self.stdout.write("Generating Sensors & Readings...")
        appliances = ["HVAC", "Server Rack", "Main Lighting", "Industrial Refrigerator"]
        
        all_sensors = []
        for building in buildings:
            # 2 sensors per building
            for i in range(2):
                sensor = Sensor.objects.create(
                    building=building,
                    appliance_type=random.choice(appliances)
                )
                all_sensors.append(sensor)

                # 100 readings per sensor
                readings = []
                now = timezone.now()
                for j in range(100):
                    # Step backwards in time by 1 hour for each reading
                    reading_time = now - timedelta(hours=j)
                    readings.append(EnergyReading(
                        sensor=sensor,
                        timestamp=reading_time,
                        voltage=round(random.uniform(215.0, 245.0), 2),
                        current=round(random.uniform(5.0, 45.0), 2),
                        power_factor=round(random.uniform(0.75, 0.99), 2)
                    ))
                # bulk_create is much faster than saving 100 times individually!
                EnergyReading.objects.bulk_create(readings) 

        self.stdout.write("Generating Anomalies...")
        anomaly_types = ['Spike', 'Overload', 'Fault']
        for _ in range(12): # At least 10 anomalies
            Anomaly.objects.create(
                sensor=random.choice(all_sensors),
                anomaly_type=random.choice(anomaly_types),
                description="Automated system detected irregular power patterns.",
                timestamp=timezone.now() - timedelta(days=random.randint(1, 5))
            )

        self.stdout.write(self.style.SUCCESS("Successfully generated all simulated IoT data!"))