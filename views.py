from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Post
# Create your views here.
# def index(request):
#     return HttpResponse("this is my homepage")

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request,'blog/home.html',{'posts':posts})
    
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/blogdetail.html', {'post': post})