# from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, DetailView, FormView, CreateView, UpdateView, DeleteView
from django.views.generic.base import RedirectView
from django.views.generic.list import ListView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from blog.models import Post
from blog.forms import PostForm

# Create your views here.


'''
def indexView(request):
    """
    A function based view to show index page
    """
    return render(request, 'index.html')
'''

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
'''

''' FBV for redirect
from django.shortcuts import redirect
def redirectToDjango(request):
    return redirect('https://django.com')
'''


class RedirectToDjango(RedirectView):
    url = 'https://django.com'


class PostListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'blog.view_post'
    # model = Post
    context_object_name = 'posts'
    # paginate_by = 2
    ordering = '-id'

    def get_queryset(self):
        posts = Post.objects.filter(status=True)
        return posts


class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post


'''
class PostCreateView(FormView):
    template_name = 'contact.html'
    form_class = PostForm
    success_url = '/blog/post'

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
'''


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    success_url = '/blog/post/'

    def form_valid(self, form):
        form.instance.author = self.request.user.profile
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UpdateView):

    model = Post
    form_class = PostForm
    success_url = reverse_lazy('blog:post-list')


class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('blog:post-list')
