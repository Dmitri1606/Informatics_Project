from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import ForumTopic
from .forms import TopicForm, CommentForm

def index(request):
    query = request.GET.get('q')
    if query:
        topics = ForumTopic.objects.filter(
            Q(title__icontains=query) | Q(comments__text__icontains=query)
        ).distinct()
    else:
        topics = ForumTopic.objects.all()
    return render(request, 'community/index.html', {'topics': topics, 'query': query})

def create_topic(request):
    if request.method == 'POST':
        form = TopicForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = TopicForm()
    return render(request, 'community/create_topic.html', {'form': form})

def topic_detail(request, topic_id):
    topic = get_object_or_404(ForumTopic, pk=topic_id)
    comments = topic.comments.all()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.topic = topic
            comment.save()
            return redirect('topic_detail', topic_id=topic.id)
    else:
        form = CommentForm()

    return render(request, 'community/topic_detail.html', {
        'topic': topic,
        'comments': comments,
        'form': form,
    })