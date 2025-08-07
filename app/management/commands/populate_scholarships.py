from django.core.management.base import BaseCommand
from app.models import Scholarship
from datetime import date


class Command(BaseCommand):
    help = 'Populate scholarship data'

    def handle(self, *args, **options):
        scholarships_data = [
            {
                'name': 'MAECI',
                'provider': 'Italian Gov.',
                'description': 'Government scholarships for international students pursuing Master\'s, PhD, AFAM, and Research programs in Italy.',
                'eligibility': 'Foreign resident, academic merit',
                'scholarship_type': 'GOVT',
                'amount': 900.00,  # Monthly amount
                'deadline': date(2025, 5, 16),
            },
            {
                'name': 'DSU',
                'provider': 'Regional Agencies',
                'description': 'Regional scholarships available for all study levels, varying by region. Includes tuition, housing, meals and stipend.',
                'eligibility': 'Low income via ISEE Parificato',
                'scholarship_type': 'GOVT',
                'amount': 6500.00,
                'deadline': None,  # Varies by region - July typically
            },
            {
                'name': 'Bologna Talents',
                'provider': 'University of Bologna',
                'description': 'Merit-based scholarships for Master\'s programs at the University of Bologna.',
                'eligibility': 'Academic excellence',
                'scholarship_type': 'UNI',
                'amount': 6500.00,
                'deadline': None,  # Before enrollment (2025/26)
            },
            {
                'name': 'Padua Excellence',
                'provider': 'University of Padua',
                'description': 'Full scholarships and tuition waivers for Bachelor\'s and Master\'s programs taught in English.',
                'eligibility': 'Non-Italian, high merit',
                'scholarship_type': 'UNI',
                'amount': None,  # Full scholarships & tuition waiver
                'deadline': None,  # Varies by call
            },
            {
                'name': 'Milan Excellence',
                'provider': 'University of Milan',
                'description': 'Merit-based scholarships for Master\'s programs including stipend, fee waiver and accommodation.',
                'eligibility': 'Merit + early application',
                'scholarship_type': 'UNI',
                'amount': 6000.00,
                'deadline': date(2025, 5, 31),
            },
            {
                'name': 'Trento Merit',
                'provider': 'University of Trento',
                'description': 'Merit-based scholarships for first-year Non-EU students with fee waiver.',
                'eligibility': 'High admission ranking',
                'scholarship_type': 'UNI',
                'amount': 7800.00,  # Average between 7,200-8,500
                'deadline': None,  # Rolling
            },
            {
                'name': 'SNS PhD',
                'provider': 'Scuola Normale Superiore',
                'description': 'Full scholarships with research funding for PhD programs at Italy\'s most prestigious institution.',
                'eligibility': 'Competitive merit-based',
                'scholarship_type': 'RESEARCH',
                'amount': None,  # Full scholarship + research funding
                'deadline': None,  # See official call
            },
            {
                'name': 'Bocconi Merit',
                'provider': 'Bocconi University',
                'description': 'Merit-based tuition waivers for Bachelor\'s and Master\'s programs at this renowned business school.',
                'eligibility': 'Admission test + merit',
                'scholarship_type': 'UNI',
                'amount': 13000.00,  # Up to €13K/year
                'deadline': None,  # Rolling
            },
            {
                'name': 'Erasmus Mundus',
                'provider': 'EU international programs',
                'description': 'Full coverage scholarships for Master\'s and PhD programs with travel allowance.',
                'eligibility': 'Admission to consortium program',
                'scholarship_type': 'GOVT',
                'amount': None,  # Full coverage + travel
                'deadline': None,  # Varied per program
            },
        ]

        # Clear existing scholarships first
        self.stdout.write('Clearing existing scholarships...')
        Scholarship.objects.all().delete()

        # Create new scholarships
        self.stdout.write('Creating new scholarships...')
        for scholarship_data in scholarships_data:
            scholarship = Scholarship.objects.create(**scholarship_data)
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully created scholarship: {scholarship.name}'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated {len(scholarships_data)} scholarships'
            )
        )
