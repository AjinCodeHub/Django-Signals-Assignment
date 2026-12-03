import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student, SignalLog

@receiver(post_save, sender=Student)
def student_created(sender, instance, created, **kwargs):
    if created:
        print("\n--- SIGNAL EXECUTED ---")
        # Q1: Prove synchronous execution
        print("Signal started")
        time.sleep(2)
        print("Signal finished")
        # Q2: Prove same thread execution
        print("Signal Thread ID:", threading.get_ident())
        # Q3: Database transaction demonstration
        SignalLog.objects.create(message=f"Student created: {instance.name}")
        print("Signal database operation completed")