from rest_framework import serializers
import re

class ResumeSerializer(serializers.Serializer):
    full_name = serializers.CharField(min_length=2, max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=20)
    linkedin = serializers.CharField(max_length=500, required=False, allow_blank=True)
    github = serializers.CharField(max_length=500, required=False, allow_blank=True)
    summary = serializers.CharField(max_length=1000, required=False, allow_blank=True)
    highest_education = serializers.CharField(max_length=200)
    professional_experience = serializers.CharField(max_length=2000, required=False, allow_blank=True)
    internships = serializers.CharField(max_length=2000, required=False, allow_blank=True)
    technical_skills = serializers.CharField(max_length=1000)
    project_details = serializers.CharField(max_length=2000, required=False, allow_blank=True)
    interests = serializers.CharField(max_length=500, required=False, allow_blank=True)
    resume_file = serializers.FileField(required=False)

    def validate_linkedin(self, value):
        """Validate LinkedIn URL - accepts with or without http/https"""
        if not value or value.strip() == '':
            return value
        
        # Check if it looks like a LinkedIn URL
        if 'linkedin.com' not in value.lower():
            raise serializers.ValidationError("Please enter a valid LinkedIn URL (e.g., linkedin.com/in/username)")
        
        # Add https:// if not present
        if not value.startswith(('http://', 'https://')):
            value = 'https://' + value
        
        return value

    def validate_github(self, value):
        """Validate GitHub URL - accepts with or without http/https"""
        if not value or value.strip() == '':
            return value
        
        # Check if it looks like a GitHub URL
        if 'github.com' not in value.lower():
            raise serializers.ValidationError("Please enter a valid GitHub URL (e.g., github.com/username)")
        
        # Add https:// if not present
        if not value.startswith(('http://', 'https://')):
            value = 'https://' + value
        
        return value
