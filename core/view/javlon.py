from django.shortcuts import render, redirect
from core.models import News,Comment

def view(request,pk):
    one_new=News.objects.filter(id=pk).first()
    if not one_new:
        return redirect('home')
    one_new.increase_view()

    if request.POST:
        user =request.POST('user')
        message =request.POST('message')
        parent_id=request.POST('parent_id',None)

        Comment.objects.create(
            news=one_new,
            user=user,
            message=message,
            parent_id=parent_id)

        comments=Comment.objects.filter(is_sub=False,news=one_new).order_by('-id')

    ctx={
        "one_new":one_new,
        'comments':comments,
    }
    return render(request,'view.html',ctx)



