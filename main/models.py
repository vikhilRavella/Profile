from django.db import models

class About(models.Model):
    name = models.CharField(max_length=100)
    introduction = models.TextField()
    career_objective = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='profile/')
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    salesforce_url = models.URLField(blank=True)
    resume_pdf = models.FileField(upload_to='resumes/', blank=True, null=True)

    def __str__(self):
        return self.name
class Certification(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, blank=True)
    date = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.title

class Achievement(models.Model):
    title = models.CharField(max_length=200)
    date = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('Technical', 'Technical'),
        ('Soft', 'Soft'),
    ]
    name = models.CharField(max_length=50)
    level = models.PositiveIntegerField(default=80)  # 0-100
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.name

class Experience(models.Model):
    position = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()

    def __str__(self):
        return f'{self.position} at {self.company}'

class Education(models.Model):
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    year = models.CharField(max_length=20)
    achievements = models.TextField(blank=True)

    def __str__(self):
        return f'{self.degree} at {self.institution}'

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.ManyToManyField(Skill, related_name='projects')
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)

    def __str__(self):
        return self.title

class Hobby(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
