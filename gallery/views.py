from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib import messages
from .models import Exhibit, Exhibition, Tour
from .forms import ExhibitFilterForm, ExhibitForm


class HomeView(TemplateView):
    template_name = 'index.html'


class ExhibitListView(ListView):
    model = Exhibit
    template_name = 'exhibit_list.html'
    context_object_name = 'exhibits'
    paginate_by = 6

    def get_queryset(self):
        qs = super().get_queryset().select_related('hall')
        q = self.request.GET.get('q', '').strip()
        hall = self.request.GET.get('hall', '').strip()
        year_from = self.request.GET.get('year_from', '').strip()

        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(author__icontains=q))
        if hall.isdigit():
            qs = qs.filter(hall_id=int(hall))
        if year_from.isdigit():
            qs = qs.filter(creation_year__gte=int(year_from))
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = ExhibitFilterForm(self.request.GET or None)
        query_params = self.request.GET.copy()
        query_params.pop('page', None)
        context['query_string'] = query_params.urlencode()
        return context


class ExhibitDetailView(DetailView):
    model = Exhibit
    template_name = 'exhibit_detail.html'
    context_object_name = 'exhibit'


class ExhibitCreateView(CreateView):
    model = Exhibit
    form_class = ExhibitForm
    template_name = 'exhibit_form.html'
    success_url = reverse_lazy('gallery:exhibit_list')

    def form_valid(self, form):
        messages.success(self.request, 'Экспонат успешно добавлен!')
        return super().form_valid(form)


class ExhibitUpdateView(UpdateView):
    model = Exhibit
    form_class = ExhibitForm
    template_name = 'exhibit_form.html'
    success_url = reverse_lazy('gallery:exhibit_list')

    def form_valid(self, form):
        messages.success(self.request, 'Данные экспоната обновлены!')
        return super().form_valid(form)


class ExhibitDeleteView(DeleteView):
    model = Exhibit
    template_name = 'exhibit_confirm_delete.html'
    success_url = reverse_lazy('gallery:exhibit_list')

    def form_valid(self, form):
        messages.success(self.request, 'Экспонат удалён из базы.')
        return super().form_valid(form)


class ExhibitionListView(ListView):
    model = Exhibition
    template_name = 'exhibition_list.html'
    context_object_name = 'exhibitions'

    def get_queryset(self):
        qs = super().get_queryset().prefetch_related('exhibits')
        date = self.request.GET.get('date', '')
        if date:
            qs = qs.filter(start_date__lte=date, end_date__gte=date)
        return qs


class TourCreateView(CreateView):
    model = Tour
    template_name = 'tour_form.html'
    fields = ['exhibition', 'tour_date', 'tour_time', 'guide', 'group_name']
    success_url = reverse_lazy('gallery:exhibition_list')

    def form_valid(self, form):
        messages.success(self.request, 'Группа успешно записана на экскурсию!')
        return super().form_valid(form)
