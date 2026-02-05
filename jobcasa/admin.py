from django.contrib.gis import admin
from  jobcasa.models import JobSeeker, JobPosting, JobCart 
# Register your models here.

class JobSeekerAdmin(admin.ModelAdmin):
    fields = []

class JobPostingAdmin(admin.GISModelAdmin):
    fields = []

class JobCartAdmin(admin.ModelAdmin):
    fields = []


admin.site.register(JobSeeker, JobSeekerAdmin)
admin.site.register(JobPosting, JobPostingAdmin)
admin.site.register(JobCart, JobCartAdmin)

