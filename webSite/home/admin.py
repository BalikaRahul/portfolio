from django.contrib import admin
from .models import HomeProfile, HomeStat, Specialty

admin.site.register(HomeProfile)
admin.site.register(Specialty)


@admin.register(HomeStat)
class HomeStatAdmin(admin.ModelAdmin):
    list_display = ('label', 'source', 'live_value')

    def live_value(self, obj):
        return obj.get_value()
