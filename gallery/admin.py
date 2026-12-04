from django.contrib import admin
from .models import Hall, Exhibit, Exhibition, Tour


@admin.action(description='Перенести выбранные экспонаты в первый зал')
def move_to_first_hall(modeladmin, request, queryset):
    first_hall = Hall.objects.first()
    if first_hall:
        queryset.update(hall=first_hall)


@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'creation_year', 'hall')
    list_filter = ('hall', 'creation_year', 'technique')
    search_fields = ('title', 'author', 'description')
    ordering = ('title',)
    list_select_related = ('hall',)
    readonly_fields = ('id',)
    actions = [move_to_first_hall]

    fieldsets = (
        ('Основная информация', {
            'fields': ('id', 'title', 'author', 'creation_year')
        }),
        ('Описание и расположение', {
            'fields': ('technique', 'description', 'hall')
        }),
    )


@admin.register(Exhibition)
class ExhibitionAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date')
    list_filter = ('start_date', 'end_date')
    search_fields = ('title',)
    autocomplete_fields = ('exhibits',)


admin.site.register([Hall, Tour])
