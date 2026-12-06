from django.db import models

class Tutorial(models.Model):
    title = models.CharField('Название туториала', max_length = 200)
    price = models.IntegerField('Цена (можно 0)')
    tutorialman = models.CharField('Создатель туториала', max_length = 50)
    description = models.TextField ('Описание туториала/курса')
    image = models.ImageField('Фото по приколу', upload_to = 'products/')

    def __str__(self):
        return self.title