from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import (
    Applicant, Region, CV, Resume, Skill, ResumeSkill,
    Experience, Education, Vacancy, ResumeToVacancy,
    SkillToVacancy, Progress
)
from .serializers import (
    ApplicantSerializer, RegionSerializer, CVSerializer, ResumeSerializer,
    SkillSerializer, ResumeSkillSerializer, ExperienceSerializer,
    EducationSerializer, VacancySerializer, ResumeToVacancySerializer,
    SkillToVacancySerializer, ProgressSerializer
)


class ApplicantViewSet(viewsets.ModelViewSet):
    queryset = Applicant.objects.all()
    serializer_class = ApplicantSerializer


class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer


class CVViewSet(viewsets.ModelViewSet):
    queryset = CV.objects.all()
    serializer_class = CVSerializer


class ResumeViewSet(viewsets.ModelViewSet):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer


class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer

    @action(detail=False, methods=["get"])
    def by_skill(self, request):
        skill_name = request.query_params.get("skill")
        if not skill_name:
            return Response({"error": "skill parameter required"}, status=400)

        resumes = Resume.objects.filter(resumeskill__skill__name=skill_name).distinct()
        serializer = ResumeSerializer(resumes, many=True)
        return Response(serializer.data)


class ResumeSkillViewSet(viewsets.ModelViewSet):
    queryset = ResumeSkill.objects.all()
    serializer_class = ResumeSkillSerializer


class ExperienceViewSet(viewsets.ModelViewSet):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer


class EducationViewSet(viewsets.ModelViewSet):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class VacancyViewSet(viewsets.ModelViewSet):
    queryset = Vacancy.objects.all()
    serializer_class = VacancySerializer


class ResumeToVacancyViewSet(viewsets.ModelViewSet):
    queryset = ResumeToVacancy.objects.all()
    serializer_class = ResumeToVacancySerializer


class SkillToVacancyViewSet(viewsets.ModelViewSet):
    queryset = SkillToVacancy.objects.all()
    serializer_class = SkillToVacancySerializer


class ProgressViewSet(viewsets.ModelViewSet):
    queryset = Progress.objects.all()
    serializer_class = ProgressSerializer