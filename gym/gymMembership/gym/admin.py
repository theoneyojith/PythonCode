from django.contrib import admin
from .models import Plan, Member, Trainer, Session, Booking

admin.site.register(Plan)
admin.site.register(Member)
admin.site.register(Trainer)
admin.site.register(Session)
admin.site.register(Booking)