from django.shortcuts import render, get_object_or_404
from .models import Post
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView


# def post_list(request):
#     posts = Post.published.all()
#     object_list = Post.published.all()
#     paginator = Paginator(object_list, 3)  # 3 posts in each page
#     page = request.GET.get('page')
#     try:
#         posts = paginator.page(page)
#     except PageNotAnInteger:
#         # If page is not an integer deliver the first page
#         posts = paginator.page(1)
#     except EmptyPage:
#         # If page is out of range deliver last page of results
#         posts = paginator.page(paginator.num_pages)
#     return render(request, 'blog/post/list.html', {'page': page, 'posts': posts})


def post_detail(request, year, month, day, post):
    post = get_object_or_404(Post, slug=post, status='published', publish__year=year,
                             publish__month=month, publish__day=day)
    return render(request, 'blog/post/detail.html', {'post': post})


class PostListView(ListView):
    queryset = Post.published.all()
    context_object_name = 'posts'
    paginate_by = 3
    template_name = 'blog/post/list.html'


def home(request):
    template = 'blog/home.html'
    context = {'latest_posts': Post.published.all()[:3]}
    return render(request, template, context)


def policy(request):
    template = 'blog/policy.html'
    context = {}
    return render(request, template, context)


def about(request):
    template = 'about.html'
    context = {}
    return render(request, template, context)


def faq(request):
    template = 'faq.html'
    context = {}
    return render(request, template, context)


def service(request):
    template = 'services.html'
    context = {}
    return render(request, template, context)


def terms(request):
    return render(request, 'blog/terms.html')
