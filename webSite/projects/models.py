from django.db import models

class Category(models.Model):
        category_id=models.AutoField(primary_key=True)
        category=models.CharField(max_length=250)

        class Meta:
            verbose_name= 'Category'
            verbose_name_plural='categories'


        def __str__(self):
             return self.category


class Projects(models.Model):
    id=models.AutoField(primary_key=True)
    category_name=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='projects')
    projectName= models.CharField(max_length=500)
    Tech_stack= models.CharField(max_length=500)
    summary=models.CharField(max_length=500)
    desc= models.CharField(max_length=500)
    link= models.CharField(max_length=500)
    
    class Meta:
        verbose_name= 'Project'
        verbose_name_plural='Projects'


    def __str__(self):
        return self.projectName