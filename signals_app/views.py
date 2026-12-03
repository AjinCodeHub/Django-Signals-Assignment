import threading
import time
from django.http import HttpResponse
from .models import Student

from django.db import transaction
from .models import Student, SignalLog


def test_signal(request):
    print("Before saving student")
    print("Caller Thread ID:", threading.get_ident())
    start_time = time.time()
    student = Student.objects.create(name="Ajin")
    end_time = time.time()
    print("After saving student")
    print("Total execution time:", end_time - start_time)
    return HttpResponse("Signal test completed")


def test_transaction():
    print("\n--- TEST 1: WITH ATOMIC ---")
    try:
        with transaction.atomic():
            student = Student.objects.create(name="Atomic Student")
            print("Student created")
            print("SignalLog created by receiver")
            # Force transaction rollback
            raise Exception("Testing rollback")
    except Exception:
        print("Transaction rolled back")

    print("Student exists:",Student.objects.filter(name="Atomic Student").exists())
    print("SignalLog exists:",SignalLog.objects.filter(message="Student created: Atomic Student").exists())
    print("\n--- TEST 2: WITHOUT ATOMIC ---")
    student = Student.objects.create(name="Normal Student")
    print("Student created")
    print("Student exists:",Student.objects.filter(name="Normal Student").exists())
    print("SignalLog exists:",SignalLog.objects.filter(message="Student created: Normal Student").exists())