from django.contrib import admin
from .models import ConciergeRequest

admin.site.site_header = "Ethio Diaspora Admin"
admin.site.site_title = "Ethio Diaspora"
admin.site.index_title = "Concierge Requests & Proof Tracker"


@admin.register(ConciergeRequest)
class ConciergeRequestAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'package_name',
        'pillar',
        'target_location',
        'status',
        'deposit_paid',
        'created_at',
    )
    list_filter = ('status', 'pillar', 'currency', 'deposit_paid', 'created_at')
    search_fields = ('full_name', 'email', 'whatsapp_phone', 'package_name', 'target_location')
    list_editable = ('status', 'deposit_paid')

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser