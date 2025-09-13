from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApplicantViewSet, RegionViewSet, CVViewSet, ResumeViewSet,
    SkillViewSet, ResumeSkillViewSet, EducationViewSet, ExperienceViewSet,
    VacancyViewSet, ResumeToVacancyViewSet, SkillToVacancyViewSet,
    ProgressViewSet
)

router = DefaultRouter()
router.register(r'applicant', ApplicantViewSet)
router.register(r'region', RegionViewSet)
router.register(r'cv', CVViewSet)
router.register(r'resume', ResumeViewSet)
router.register(r'skill', SkillViewSet)
router.register(r'resumeskill', ResumeSkillViewSet)
router.register(r'education', EducationViewSet)
router.register(r'experience', ExperienceViewSet)
router.register(r'vacancy', VacancyViewSet)
router.register(r'resume-to-vacancy', ResumeToVacancyViewSet)
router.register(r'skill-to-vacancy', SkillToVacancyViewSet)
router.register(r'progress', ProgressViewSet)

urlpatterns = [
    path('', include(router.urls)),
]