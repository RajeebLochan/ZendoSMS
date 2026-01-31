from django.core.management.base import BaseCommand
from subscriptions.models import SubscriptionPlan


class Command(BaseCommand):
    help = 'Create sample subscription plans'

    def handle(self, *args, **kwargs):
        # Check if plans already exist
        if SubscriptionPlan.objects.exists():
            self.stdout.write(self.style.WARNING('Subscription plans already exist!'))
            return

        # Create Basic Plan
        basic = SubscriptionPlan.objects.create(
            name="Basic",
            price=99,
            sms_limit=100,
            validity_days=30,
            description="Perfect for small businesses and personal use"
        )
        self.stdout.write(self.style.SUCCESS(f'✓ Created: {basic.name} Plan'))

        # Create Pro Plan
        pro = SubscriptionPlan.objects.create(
            name="Pro",
            price=299,
            sms_limit=500,
            validity_days=30,
            description="Most popular for growing businesses"
        )
        self.stdout.write(self.style.SUCCESS(f'✓ Created: {pro.name} Plan'))

        # Create Enterprise Plan
        enterprise = SubscriptionPlan.objects.create(
            name="Enterprise",
            price=999,
            sms_limit=2000,
            validity_days=30,
            description="For large-scale operations and high-volume users"
        )
        self.stdout.write(self.style.SUCCESS(f'✓ Created: {enterprise.name} Plan'))

        self.stdout.write(self.style.SUCCESS('\n✅ Successfully created all subscription plans!'))
