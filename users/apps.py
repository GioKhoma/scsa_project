from django.apps import AppConfig


class UsersConfig(AppConfig):
    name = 'users'

    def ready(self):
        from . import signals

        from django_celery_beat.models import PeriodicTask, CrontabSchedule
        from django.utils.timezone import now
        import json

        try:
            # Create crontab schedule: every minute
            schedule, created = CrontabSchedule.objects.get_or_create(
                minute='*',
                hour='*',
                day_of_week='*',
                day_of_month='*',
                month_of_year='*',
            )

            task_name = 'users.tasks.check_inactive_users'

            PeriodicTask.objects.get_or_create(
                crontab=schedule,
                name='Check inactive users every minute',
                task=task_name,
                defaults={
                    'start_time': now(),
                    'enabled': True,
                    'args': json.dumps([]),
                    'kwargs': json.dumps({}),
                }
            )
        except Exception as e:
            print(f"[INIT] Could not create periodic task: {e}")
