from django.db import models
from django.contrib.auth.models import User
choss={
    ('full_time', 'Full Time'),
    ('part_time', 'Part Time'),
    ('internship', 'Internship'),   
}

def upload_image(instance, filename):
    imagenmae, ext = filename.split('.')
    return 'job/{imagename}.{ext}'.format(imagename=instance.id, ext=ext)

class job(models.Model):
  user= models.ForeignKey(User, on_delete=models.CASCADE)
  title = models.CharField(max_length=100)   
  job_type = models.CharField(max_length=20, choices=choss)
  description = models.TextField(max_length=1000)
  published_at = models.DateTimeField(auto_now=True)
  vacancy = models.IntegerField(default=1)
  salary = models.IntegerField(default=0)
  experience = models.IntegerField(default=0)
  catagrey = models.ForeignKey('Catagrey', on_delete=models.CASCADE)
  image= models.ImageField(upload_to='upload_image', blank=True, null=True)
  slug= models.SlugField(blank=True, null=True)
  
  def save(self, *args, **kwargs):
      self.slug = self.title.replace(" ", "-")
      super(job, self).save(*args, **kwargs)
  def __str__(self):
      return self.title
  
  
  
class Catagrey(models.Model):
    name = models.CharField(max_length=25)
    def __str__(self):
        return self.name


class Apply(models.Model):
    job = models.ForeignKey(job,related_name='apply_job' ,on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=254)
    website = models.URLField(blank=True)
    cv = models.FileField(upload_to='apply/')
    cover_letter = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name