from django.contrib import admin
from django.db.models import Q
from .models import Client, Deal, Note
from django.urls import reverse
from django.utils.html import format_html

class ClientSearchFieldFilter(admin.SimpleListFilter):
    title = 'Search field'
    parameter_name = 'search_field'

    def lookups(self, request, model_admin):
        return (
            ('name', 'Name'),
            ('email', 'Email'),
            ('phone', 'Phone'),
        )

    def queryset(self, request, queryset):
        value = self.value()
        q = request.GET.get('q', '').strip()
        if value and q:
            return queryset.filter(**{f"{value}__icontains": q})
        return queryset


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['deal', 'text', 'created_at']

    def get_changeform_initial_data(self, request):
        initial = super().get_changeform_initial_data(request)
        deal_id = request.GET.get('deal')  # Ищем именно deal=<id>
        if deal_id:
            initial['deal'] = deal_id
        return initial


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ['title', 'client', 'status', 'amount', 'created_at']
    list_filter = ['status']
    readonly_fields = ['notes_button']

    def get_changeform_initial_data(self, request):
        initial = super().get_changeform_initial_data(request)
        client_id = request.GET.get('client')
        if client_id:
            initial['client'] = client_id
        return initial

    def notes_button(self, obj):
        if obj.pk:
            changelist_url = reverse('admin:core_note_changelist') + f'?deal__id__exact={obj.pk}'
            add_note_url = reverse('admin:core_note_add') + f'?deal={obj.pk}'  # <- ключевой момент
            return format_html(
                '<a class="button" href="{}">Show notes</a> &nbsp; <a class="button" href="{}">Add note</a>',
                changelist_url, add_note_url
            )
        return ""
    notes_button.short_description = "Notes"


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']

    search_fields = ['name', 'email', 'phone']

    readonly_fields = ['create_deal_button', 'show_deals_button']

    list_filter = [ClientSearchFieldFilter]

    def create_deal_button(self, obj):
        if obj.pk:
            url = reverse('admin:core_deal_add') + f'?client={obj.pk}'
            return format_html('<a class="button" href="{}">Create a deal</a>', url)
        return ""
    create_deal_button.short_description = "Create a deal"

    def show_deals_button(self, obj):
        if obj.pk:
            url = reverse('admin:core_deal_changelist') + f'?client__id__exact={obj.pk}'
            return format_html('<a class="button" href="{}">Show deals</a>', url)
        return ""
    show_deals_button.short_description = "Show deals"

    def change_view(self, request, object_id, form_url='', extra_context=None):
        if extra_context is None:
            extra_context = {}

        deal_add_url = reverse('admin:core_deal_add') + f'?client={object_id}'
        extra_context['create_deal_url'] = deal_add_url

        return super().change_view(request, object_id, form_url, extra_context=extra_context)

