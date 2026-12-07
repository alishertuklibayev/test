# import datetime, time
# from django.db import models
# from django.utils.text import slugify
#
#
# # Create your models here.
#
#
#
#
#
# class Category(models.Model):
#     name = models.CharField(max_length=55)
#     slug = models.SlugField(max_length=55, null=True, blank=True, editable=False)
#     is_menu = models.BooleanField(default=True, verbose_name='Menuda Ko\'rinishi')
#
#     def save(self, *args, **kwargs):
#         if not self.slug:
#             self.slug = slugify(self.name)
#         return super(Category, self).save(*args, **kwargs)
#
#     def get_menu(self):
#         return f"✅ Menuda ko'rinadi" if self.is_menu else "❌ Menuda Ko'rinmaydi"
#
#
#     def __str__(self):
#         return f'{self.name}'
#
#
#
#     class Meta:
#         verbose_name = 'Kategoriya'
#         verbose_name_plural = '1. Kategoriyalar'
#
#
# class News(models.Model):
#     title = models.CharField(max_length=255)
#     short_desc = models.TextField()
#     description = models.TextField()
#
#
#
#     image = models.ImageField(upload_to='news/', null = True)
#     tags = models.CharField(max_length=255)
#     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
#
#     view = models.PositiveIntegerField(default=0, editable=False)
#     created = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return f"{self.title}"
#
#     # def get_created(self):
#     #     now = timezone.now()
#     #     created = self.created
#     #     minut = (now - created).total_seconds() //60
#     #     if minut < 2:
#     #         return "Hozirgina"
#     #     elif 2 <= minut < 60:
#     #         return f"{minut} oldin"
#     #     elif 59 < minut < 24*60:
#     #         return created.strftime('%H:%H')
#     #     else:
#     #         return created.strftime('%H:%M / %d.%m.%Y')
#
#     def get_created(self):
#         now = datetime.datetime.now()
#         created = self.created
#         minut = int((now - created).total_seconds() // 60)
#
#         if minut < 2:
#             return "Hozirgina"
#         elif minut < 60:
#             return f"{int(minut)}min ago"
#         elif minut < 24 * 60:
#             return created.strftime('%H:%M')
#         else:
#             return created.strftime('%H:%M / %d.%m.%Y')
#
#     def save(self, *args, **kwargs):
#         if '#' not in self.tags:
#             self.tags = "#" + "#".join(self.tags.split())
#         return super(New, self).save(*args, **kwargs)
#
#     def get_all_image(self):
#         return self.images.all()
#
#     class Meta:
#         verbose_name = 'Yangilik'
#         verbose_name_plural = '2. Yangiliklar'
#
#
# class NewImage(models.Model):
#     new = models.ForeignKey(News, on_delete=models.CASCADE, related_name='images')
#     image = models.ImageField(upload_to='news/')
#
#
# class Comment(models.Model):
#     new = models.ForeignKey(News, on_delete=models.CASCADE)
#     user = models.CharField(max_length=55)
#     message = models.TextField()
#     created = models.DateTimeField(auto_now_add=True)
#     parent = models.ForeignKey('self', related_name='subc', on_delete=models.CASCADE, null=True, blank=True)
#     is_sub = models.BooleanField(default=False, null=True, blank=True)
#
#     def save(self, *args, **kwargs):
#         if self.parent:
#             self.is_sub = True
#         return super(Comment, self).save(*args, **kwargs)
#
#     def get_created(self):
#         return self.created.strftime('%H:%M / %d.%m.%Y')
#
#
#
#
#
#
# class Subscribe(models.Model):
#     email = models.EmailField()
#     is_active = models.BooleanField(default=True)
#
#     def __str__(self):
#         return f'{self.email}'
#
#     class Meta:
#         verbose_name = 'Obunachi'
#         verbose_name_plural = 'Obunachilar'
#
#
#
# class Contact(models.Model):
#     user = models.CharField(max_length=56)
#     phone = models.CharField(max_length=20)
#     message = models.TextField()
#     is_contacted = models.BooleanField(default=False)
#     is_trash = models.BooleanField(default=False)
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#









# from django.db import models
# from django.utils.text import slugify
# from django.contrib.auth.models import User
#
#
# # Create your models here.
#
# class Category(models.Model):
#     name = models.CharField("Nomi", max_length=100)
#     slug = models.SlugField(unique=True)
#
#     class Meta:
#         verbose_name = "Kategoriya"
#         verbose_name_plural = "Kategoriyalar"
#
#     def __str__(self):
#         return self.name
#
#
# class News(models.Model):
#     title = models.CharField("Sarlavha", max_length=200)
#     slug = models.SlugField(unique=True)
#     content = models.TextField("Matn")
#     image = models.ImageField("Rasm", upload_to='news/', blank=True, null=True)
#     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
#     author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     is_published = models.BooleanField("Chop etilgan", default=True)
#     views = models.PositiveIntegerField(default=0)
#
#     class Meta:
#         ordering = ['-created_at']
#         verbose_name = "Yangilik"
#         verbose_name_plural = "Yangiliklar"
#
#     def __str__(self):
#         return self.title
#
#
#     def increase_view(self):
#         self.views+=1
#         self.save()
#
#
# class Comment(models.Model):
#     new=models.ForeignKey(News,on_delete=models.CASCADE)
#     user=models.CharField(max_length=55)
#     message=models.TextField()
#     created=models.DateTimeField(auto_now_add=True)
#     parent=models.ForeignKey('self',related_name='subc',on_delete=models.CASCADE,null=True,blank=True)
#     is_sub=models.BooleanField(default=False,null=True,blank=True)
#
#     def save(self,*args,**kwargs):
#         if self.parent:
#             self.is_sub=True
#         return super(Comment,self).save(*args,**kwargs)






import datetime

from django.db import models

# Create your models here.

# from django.db.models.manager import BaseManager
from django.utils.text import slugify



class Category(models.Model):
    name = models.CharField(max_length=55)
    slug = models.SlugField(max_length=55, null=True, blank=True, editable=False)
    is_menu = models.BooleanField(default=True, verbose_name='Menuda korinishi')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super(Category, self).save(*args, **kwargs)

    def get_menu(self):
        return f"✔ menuda korinadi" if self.is_menu else "❌ menuda korinmaydi"

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'kategoya'
        verbose_name_plural = '1. kategoyalar'


class New(models.Model):
    title = models.CharField(max_length=255)
    short_desc = models.TextField()
    description = models.TextField()

    image = models.ImageField(upload_to='news/', null=True)
    tags = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')

    view = models.PositiveIntegerField(default=0, editable=False)
    created = models.DateTimeField(auto_now_add=True)

    def increase_view(self):
        self.view += 1
        self.save()


    def get_desc(self):
        return self.description.split('\n')

    def get_short_desc(self):
        return self.short_desc.split('\n')

    def get_tags(self):
        return self.tags.strip('#').split('#')



    def __str__(self):
        return f'{self.title}'

    def get_created(self):
        now = datetime.datetime.now()
        created = self.created
        minut = (now - created).total_seconds() // 60
        if minut < 2:
            return "Hozirgina"
        elif 2 <= minut < 60:
            return f"{int(minut)}min oldin"
        elif 59 < minut < 24 * 60:
            return created.strftime('%H :%M')
        else:
            return created.strftime('%H :%M /%d.%m.%Y')

    def save(self, *args, **kwargs):
        if '#' not in self.tags:
            self.tags = "#" + " #".join(self.tags.split())
        return super(New, self).save(*args, **kwargs)

    def get_all_image(self):
        return self.images.all()

    class Meta:
        verbose_name = 'yangilik'
        verbose_name_plural = '2. yangiliklar'

class NewImage(models. Model) :
    new = models.ForeignKey(New, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='news/')


class Comment(models.Model) :
    new = models.ForeignKey(New, on_delete=models.CASCADE)
    user = models. CharField(max_length=55)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey('self', related_name='subc', on_delete=models. CASCADE, null=True, blank=True)
    is_sub = models.BooleanField(default=False, null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.parent:
                self.is_sub = True
        return super(Comment, self).save(*args, ** kwargs)

    def get_created(self):
        now = datetime.datetime.now()
        created = self.created
        minut = (now - created).total_seconds() // 60
        if minut < 2:
            return "Hozirgina"
        elif 2 <= minut < 60:
            return f"{int(minut)}min oldin"
        elif 59 < minut < 24 * 60:
            return created.strftime('%H :%M')
        else:
            return created.strftime('%H :%M /%d.%m.%Y')


class Subscribe(models.Model):
    email = models.EmailField()
    is_active = models.BooleanField(default=True)

    def __str__ (self):
        return f'{self.email}'

    class Meta:
        verbose_name = 'Obunachi'
        verbose_name_plural = 'Obunachilar'


class Contact(models.Model) :
    user = models.CharField(max_length=56)
    phone = models.CharField(max_length=20)
    message = models. TextField()
    is_contacted = models.BooleanField(default=False)
    is_trash = models.BooleanField(default=False)

