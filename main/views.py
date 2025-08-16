from django.shortcuts import render
from .models import About, Experience, Education, Project, Skill, Hobby, Certification, Achievement
from django.utils import timezone

def home(request):
    about = About.objects.first()
    experiences = Experience.objects.all().order_by('-start_date')
    education_list = Education.objects.all().order_by('-year')
    projects = Project.objects.all()
    hobbies = Hobby.objects.all()
    certifications = Certification.objects.all()
    achievements = Achievement.objects.all()
    # Group skills by category
    skills = Skill.objects.all()
    skills_by_category = {}
    for skill in skills:
        skills_by_category.setdefault(skill.category, []).append(skill)
    context = {
        'about': about,
        'experiences': experiences,
        'education_list': education_list,
        'projects': projects,
        'hobbies': hobbies,
        'certifications': certifications,
        'achievements': achievements,
        'skills_by_category': skills_by_category,
        'now': timezone.now(),
        'site_title': about.name if about else "My Portfolio",
    }
    return render(request, 'main/base.html', context)