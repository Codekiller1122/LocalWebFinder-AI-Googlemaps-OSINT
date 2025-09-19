from django.core.management.base import BaseCommand
from finder.models import Business
class Command(BaseCommand):
    help = 'Seed demo businesses'
    def handle(self, *args, **options):
        Business.objects.update_or_create(name='Corner Cafe', defaults={'address':'12 Main St','city':'Brooklyn','phone':'+10000000001','has_website':False,'lat':40.7128,'lng':-74.0060,'source':'seed'})
        Business.objects.update_or_create(name='Green Grocers', defaults={'address':'45 Market Rd','city':'Brooklyn','phone':'+10000000002','has_website':True,'website':'https://greengrocers.example','lat':40.7138,'lng':-74.0070,'source':'seed'})
        self.stdout.write(self.style.SUCCESS('Seeded demo businesses.'))
