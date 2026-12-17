from django.db import models

class Plan(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration_days = models.PositiveBigIntegerField()

    def __str__(self):
        return self.name

class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    join_date = models.DateField()
    plan = models.ForeignKey(
        Plan,
        on_delete=models.PROTECT,
        related_name="members"
    )

    def __str__(self):
        return self.name

class Trainer(models.Model):
    name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Session(models.Model):
    SESSION_TYPES = [
        ("WT", "Weight Training"),
        ("CA", "Cardio"),
        ("YG", "Yoga")
    ]

    session_type = models.CharField(max_length=2, choices=SESSION_TYPES)
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    start_time = models.DateTimeField()
    capacity = models.PositiveBigIntegerField(default=10)

    def __str__(self):
        return f"{self.get_session_type_display()} with {self.trainer}"

class Booking(models.Model):
    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name="bookings"
    )
    session = models.ForeignKey(
        Session,
        on_delete=models.CASCADE,
        related_name="bookings"
    )
    booked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["member", "session"],
                name= "unique_booking"
            )
        ]

    def __str__(self):
        return f"{self.member} -> {self.session}"