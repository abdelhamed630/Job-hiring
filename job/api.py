from .serializers import JobSerializer
from .models import job as Job
from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(['GET'])
def job_list(request):
    jobs = Job.objects.all()
    serializer = JobSerializer(jobs, many=True).data
    return Response({'data': serializer})

@api_view(['GET'])
def job_detail(request, pk):
    job = Job.objects.get(id=pk)
    serializer = JobSerializer(job).data
    return Response({'data': serializer})