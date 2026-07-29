from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from .forms import PostForm, CommentForm,SearchForm, EmailPostForm
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.core.mail import send_mail
from taggit.models import Tag
from django.db.models import Q


# Display all blog posts
def post_list(request, tag_slug=None):
    # Get all posts
    post_list = Post.objects.all()
    tag = None
    # Filter by tag
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        post_list = post_list.filter(tags__in=[tag])
    # Pagination
    paginator = Paginator(post_list, 1)
    page = request.GET.get('page')
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    return render(
        request,
        'blog/post/list.html',
        {
            'posts': posts,
            'tag': tag,
        }
    )

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('blog:post_list')

    else:
        form = PostForm()

    return render(
        request,
        'blog/post/create.html',
        {'form': form}
    )

# Display a single blog post and handle comments
def post_detail(request, year, month, day, post):

    post = get_object_or_404(
        Post,
        slug=post,
        publish__year=year,
        publish__month=month,
        publish__day=day
    )

    # Display only approved comments
    comments = post.comments.filter(active=True)

    new_comment = None

    # Save a new comment
    if request.method == 'POST':

        comment_form = CommentForm(data=request.POST)

        if comment_form.is_valid():

            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()

    else:

        comment_form = CommentForm()

    return render(
        request,
        'blog/post/detail.html',
        {
            'post': post,
            'comments': comments,
            'new_comment': new_comment,
            'comment_form': comment_form
        }
    )

def post_share(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    sent = False

    if request.method == 'POST':

        form = EmailPostForm(request.POST)

        if form.is_valid():

            cd = form.cleaned_data

            subject = (
                f"{cd['name']} recommends you read "
                f"'{post.title}'"
            )

            message = (
                f"Read '{post.title}' at:\n\n"
                f"{request.build_absolute_uri(post.get_absolute_url())}\n\n"
                f"Comments:\n"
                f"{cd['comments']}"
            )

            send_mail(
                subject,
                message,
                cd['email'],
                [cd['to']]
            )

            sent = True

    else:

        form = EmailPostForm()

    return render(
        request,
        'blog/post/share.html',
        {
            'post': post,
            'form': form,
            'sent': sent
        }
    )


# Update an existing blog post
def post_update(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':

        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()
            return redirect('blog:post_list')

    else:

        form = PostForm(instance=post)

        return render(
        request,
        'blog/post/update.html',
        {
            'form': form,
            'post': post
        }
    )

# Delete a blog post
def post_delete(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        post.delete()
        return redirect('blog:post_list')

    return render(
        request,
        'blog/post/delete.html',
        {
            'post': post
        }
    )

def post_search(request):
    form = SearchForm()
    query = None
    results = []

    if 'query' in request.GET:
        form = SearchForm(request.GET)

        if form.is_valid():
            query = form.cleaned_data['query']

            results = Post.objects.filter(
                Q(title__icontains=query) |
                Q(body__icontains=query)
            )

    return render(
        request,
        'blog/post/search.html',
        {
            'form': form,
            'query': query,
            'results': results
        }
    )

