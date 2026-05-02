from django import forms
from .models import ForumTopic, Comment

class TopicForm(forms.ModelForm):
    class Meta:
        model = ForumTopic
        fields = ['title', 'description']
        labels = {
            'title': 'Заголовок темы',
            'description': 'Краткое описание',
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author', 'text']
        labels = {
            'author': 'Ваше имя',
            'text': 'Сообщение',
        }
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Введите сообщение...'}),
        }