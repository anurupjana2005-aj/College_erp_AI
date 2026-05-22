from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/',    include('students.urls',    namespace='students')),
    path('faculty/',     include('faculty.urls',     namespace='faculty')),
    path('attendance/',  include('attendance.urls',  namespace='attendance')),
    path('exams/',       include('exams.urls',       namespace='exams')),
    path('fees/',        include('fees.urls',        namespace='fees')),
    path('timetable/',   include('timetable.urls',   namespace='timetable')),
    path('placement/',   include('placement.urls',   namespace='placement')),
    path('ai/',          include('ai_assistant.urls',namespace='ai_assistant')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
