from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Course
from .forms import CourseForm
import random

def course_search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Course.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    return render(request, 'kyrs/search.html', {'results': results, 'query': query})

def course_detail(request, pk):
    course = get_object_or_404(Course, id=pk)
    return render(request, 'kyrs/detail.html', {'course': course})

def course_recommendations(request):
    all_courses = list(Course.objects.all())
    if len(all_courses) == 0:
        recommended = []
    elif len(all_courses) <= 3:
        recommended = all_courses
    else:
        recommended = random.sample(all_courses, 3)
    return render(request, 'kyrs/recommendations.html', {'recommended': recommended})

class CourseCreateView(LoginRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'kyrs/course_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('detail', kwargs={'pk': self.object.pk})