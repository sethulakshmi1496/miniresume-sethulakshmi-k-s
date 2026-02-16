from django.urls import path
from .views import (
    HealthCheckView, home_view, admin_login_view, 
    admin_dashboard_view, resume_detail_view, admin_logout_view,
    download_resume_view, ResumeListView, ResumeDetailAPIView
)

urlpatterns = [
    # Health Check
    path('health', HealthCheckView.as_view(), name='health-check'),
    
    # Template Routes
    path('', home_view, name='home'),
    path('admin/login', admin_login_view, name='admin-login'),
    path('admin/dashboard', admin_dashboard_view, name='admin-dashboard'),
    path('admin/logout', admin_logout_view, name='admin-logout'),
    path('admin/resume/<str:resume_id>', resume_detail_view, name='resume-detail'),
    path('admin/download/<str:resume_id>', download_resume_view, name='download-resume'),
    
    # API Routes
    path('api/resumes', ResumeListView.as_view(), name='api-resume-list'),
    path('api/resumes/<str:resume_id>', ResumeDetailAPIView.as_view(), name='api-resume-detail'),
]
