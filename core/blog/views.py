from django.shortcuts import render
from django.views.generic import TemplateView, DetailView
from django.views.generic.base import RedirectView
from django.views.generic.list import ListView

from blog.models import Post

# Create your views here.


'''
def indexView(request):
    """
    A function based view to show index page
    """
    return render(request, 'index.html')
'''


class IndexView(TemplateView):
    """
    A class based view to show index page
    """
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.all()
        return context


''' FBV for redirect
from django.shortcuts import redirect
def redirectToDjango(request):
    return redirect('https://django.com')
'''

class RedirectToDjango(RedirectView):
    url = 'https://django.com'


class PostListView(ListView):
    # model = Post
    context_object_name = 'posts'
    # paginate_by = 2
    ordering = '-id'

    def get_queryset(self):
        posts = Post.objects.filter(status=True)
        return posts


class PostDetailView(DetailView):
    model = Post