from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy

from .models import Projeto
from .forms import ProjetoForm, IntegranteFormSet
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

class AutorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user == self.get_object().autor

class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"
    context_object_name = "projeto"

class ProjetoCreateView(LoginRequiredMixin, CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['integrante_formset'] = IntegranteFormSet(self.request.POST)
        else:
            context['integrante_formset'] = IntegranteFormSet()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        integrante_formset = context['integrante_formset']
        if form.is_valid() and integrante_formset.is_valid():
            self.object = form.save(commit=False)
            self.object.autor = self.request.user
            self.object.save()
            integrante_formset.instance = self.object
            integrante_formset.save()
            return redirect('projetos:detalhe', pk=self.object.pk)
        else:
            return self.render_to_response(self.get_context_data(form=form))

class ProjetoUpdateView(LoginRequiredMixin, AutorRequiredMixin, UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['integrante_formset'] = IntegranteFormSet(self.request.POST, instance=self.object)
        else:
            context['integrante_formset'] = IntegranteFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        integrante_formset = context['integrante_formset']
        if form.is_valid() and integrante_formset.is_valid():
            self.object = form.save()
            integrante_formset.instance = self.object
            integrante_formset.save()
            return redirect('projetos:detalhe', pk=self.object.pk)
        else:
            return self.render_to_response(self.get_context_data(form=form))

class ProjetoDeleteView(LoginRequiredMixin, AutorRequiredMixin, DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")
