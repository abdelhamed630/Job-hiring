from django.shortcuts import get_object_or_404, redirect, render
from .models import job
from django.core.paginator import Paginator
from .form import ApplyForm, JobForm, ProductFilter
from django.contrib.auth.decorators import login_required
from django.core.cache import cache

@login_required
def job_list(request):
    # فقط خزن الـ queryset في الكاش
    cache_key = f"job_list_{request.GET.urlencode()}"
    Jobs = cache.get(cache_key)

    if not Jobs:
        Jobs = job.objects.all()
        myfilter = ProductFilter(request.GET, queryset=Jobs)
        Jobs = myfilter.qs
        cache.set(cache_key, Jobs, 300)  # فقط queryset، بدون myfilter
    else:
        # لو استخدمنا الكاش، لازم نعيد إنشاء الـ filter للعرض
        myfilter = ProductFilter(request.GET, queryset=Jobs)

    paginator = Paginator(Jobs, 5)
    page_number = request.GET.get("page")
    Jobs = paginator.get_page(page_number)
    
    context = {'job': Jobs, 'myfilter': myfilter}
    return render(request, 'jobs/jobs.html', context)

# ==========================
# Job Detail مع Caching
# ==========================
@login_required
def job_detail(request, slug):
    cache_key = f"job_detail_{slug}"
    Job = cache.get(cache_key)

    if not Job:
        Job = get_object_or_404(job, slug=slug)
        cache.set(cache_key, Job, 300)  # 5 دقائق

    if request.method == 'POST':
        form = ApplyForm(request.POST, request.FILES)
        if form.is_valid():
            myform = form.save(commit=False)
            myform.job = Job
            myform.save()
            # بعد إضافة طلب التقديم، يمكن مسح cache detail لو حابب
            cache.delete(cache_key)
            return redirect('job_detail', slug=Job.slug)
        else:
            print(form.errors)  
    else:
        form = ApplyForm()
    
    context = {'job': Job, 'form': form}
    return render(request, 'jobs/job_details.html', context)

# ==========================
# Add Job
# ==========================
@login_required
def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST, request.FILES)
        if form.is_valid():
            myform = form.save(commit=False)
            myform.user = request.user
            myform.save()
            # مسح الكاش بعد إضافة وظيفة جديدة
            cache.clear()  # أو cache.delete لكل مفتاح لو عايز أكثر دقة
            return redirect('job_list')  
    else:
        form = JobForm()
    
    context = {'form': form}
    return render(request, 'jobs/add_job.html', context)
