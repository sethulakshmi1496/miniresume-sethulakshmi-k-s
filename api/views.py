from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import render
from django.http import HttpResponse
from .serializers import ResumeSerializer
import uuid
import base64

# In-Memory Storage
RESUME_STORAGE = []

# Hardcoded Admin Credentials
ADMIN_USERNAME = "sethulakshmi"
ADMIN_PASSWORD = "123"

class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = []
    
    def get(self, request):
        return Response({"status": "healthy", "service": "Mini Resume Collector"}, status=status.HTTP_200_OK)

# Template Views
def home_view(request):
    """Main dashboard with resume submission form"""
    return render(request, 'home.html')

def admin_login_view(request):
    """Admin login endpoint"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            request.session['is_admin'] = True
            return render(request, 'admin_dashboard.html', {'resumes': RESUME_STORAGE})
        else:
            return render(request, 'home.html', {'error': 'Invalid credentials'})
    
    return render(request, 'home.html')

def admin_dashboard_view(request):
    """Admin dashboard to view all resumes"""
    if not request.session.get('is_admin'):
        return render(request, 'home.html', {'error': 'Unauthorized'})
    
    return render(request, 'admin_dashboard.html', {'resumes': RESUME_STORAGE})

def resume_detail_view(request, resume_id):
    """View individual resume details"""
    if not request.session.get('is_admin'):
        return render(request, 'home.html', {'error': 'Unauthorized'})
    
    resume = next((r for r in RESUME_STORAGE if r.get('id') == resume_id), None)
    if not resume:
        return render(request, 'admin_dashboard.html', {'resumes': RESUME_STORAGE, 'error': 'Resume not found'})
    
    return render(request, 'resume_detail.html', {'resume': resume})

def download_resume_view(request, resume_id):
    """Download resume file from memory"""
    if not request.session.get('is_admin'):
        return HttpResponse('Unauthorized', status=401)
    
    resume = next((r for r in RESUME_STORAGE if r.get('id') == resume_id), None)
    if not resume or not resume.get('resume_file_data'):
        return HttpResponse('File not found', status=404)
    
    # Decode base64 file data
    file_content = base64.b64decode(resume['resume_file_data'])
    filename = resume.get('resume_filename', 'resume.pdf')
    
    # Determine content type
    content_type = 'application/pdf'
    if filename.endswith('.doc'):
        content_type = 'application/msword'
    elif filename.endswith('.docx'):
        content_type = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    
    response = HttpResponse(file_content, content_type=content_type)
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response

def admin_logout_view(request):
    """Logout admin"""
    request.session.pop('is_admin', None)
    return render(request, 'home.html')

# API Views
class ResumeListView(APIView):
    parser_classes = [MultiPartParser, FormParser]
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        """List all resumes"""
        return Response(RESUME_STORAGE, status=status.HTTP_200_OK)

    def post(self, request):
        """Submit a new resume"""
        serializer = ResumeSerializer(data=request.data)
        
        if serializer.is_valid():
            resume_data = serializer.validated_data
            
            # Check for duplicate email
            existing = next((r for r in RESUME_STORAGE if r.get('email') == resume_data.get('email')), None)
            if existing:
                return Response({"detail": "Resume with this email already exists."}, status=status.HTTP_400_BAD_REQUEST)

            # Handle file upload - store in memory as base64
            file_data = None
            filename = None
            if 'resume_file' in resume_data and resume_data['resume_file']:
                uploaded_file = resume_data['resume_file']
                filename = uploaded_file.name
                # Read file content and encode to base64 for in-memory storage
                file_content = uploaded_file.read()
                file_data = base64.b64encode(file_content).decode('utf-8')

            # Create resume entry with unique ID
            resume_entry = {
                'id': str(uuid.uuid4()),
                'full_name': resume_data.get('full_name'),
                'email': resume_data.get('email'),
                'phone': resume_data.get('phone'),
                'linkedin': resume_data.get('linkedin', ''),
                'github': resume_data.get('github', ''),
                'summary': resume_data.get('summary', ''),
                'highest_education': resume_data.get('highest_education'),
                'professional_experience': resume_data.get('professional_experience', ''),
                'internships': resume_data.get('internships', ''),
                'technical_skills': resume_data.get('technical_skills'),
                'project_details': resume_data.get('project_details', ''),
                'interests': resume_data.get('interests', ''),
                'resume_file_data': file_data,  # Base64 encoded file content
                'resume_filename': filename
            }
            
            RESUME_STORAGE.append(resume_entry)
            
            # Return response without file data (too large)
            response_data = resume_entry.copy()
            if 'resume_file_data' in response_data:
                response_data['resume_file_data'] = 'File uploaded successfully' if file_data else None
            
            return Response(response_data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ResumeDetailAPIView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, resume_id):
        """Get specific resume by ID"""
        resume = next((r for r in RESUME_STORAGE if r.get('id') == resume_id), None)
        if resume:
            return Response(resume, status=status.HTTP_200_OK)
        return Response({"detail": "Resume not found"}, status=status.HTTP_404_NOT_FOUND)
