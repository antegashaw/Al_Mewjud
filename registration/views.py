import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Applicant

def index(request):
    # መጀመሪያ ገጹ ሲከፈት HTML ቴምፕሌቱን ያሳያል
    return render(request, 'registration/index.html')

@csrf_exempt
def submit_application(request):
    """አዲስ አመልካች ሲመዘገብ መረጃዎችን እና ፎቶዎችን የሚቀበል"""
    if request.method == 'POST':
        try:
            # ሁሉንም መረጃዎች ከ POST እና FILES ላይ መውሰድ
            applicant = Applicant(
                post_required=request.POST.get('post_required', 'HOUSE MAID'),
                monthly_salary=request.POST.get('monthly_salary', ''),
                contract_period=request.POST.get('contract_period', '2 Years'),
                destination_country=request.POST.get('destination_country', 'SAUDI'),
                full_name=request.POST.get('full_name'),
                nationality=request.POST.get('nationality', 'ETHIOPIA'),
                passport_no=request.POST.get('passport_no'),
                date_of_issue=request.POST.get('date_of_issue') or None,
                date_of_expiry=request.POST.get('date_of_expiry') or None,
                phone_number=request.POST.get('phone_number'),
                email=request.POST.get('email', ''),
                religion=request.POST.get('religion', ''),
                place_of_birth=request.POST.get('place_of_birth', ''),
                date_of_birth=request.POST.get('date_of_birth') or None,
                age=request.POST.get('age') or None,
                height=request.POST.get('height', ''),
                weight=request.POST.get('weight', ''),
                complexion=request.POST.get('complexion', ''),
                marital_status=request.POST.get('marital_status', ''),
                no_of_children=request.POST.get('no_of_children', ''),
                education_qualification=request.POST.get('education_qualification', 'PRIMARY LEVEL'),
                english_lang=request.POST.get('english_lang', 'NO'),
                arabic_lang=request.POST.get('arabic_lang', 'NO'),
                previous_employment=request.POST.get('previous_employment', ''),
                ironing=request.POST.get('ironing', 'YES'),
                cooking=request.POST.get('cooking', 'NO'),
                baby_sitting=request.POST.get('baby_sitting', 'YES'),
                washing=request.POST.get('washing', 'YES'),
                cleaning=request.POST.get('cleaning', 'YES'),
                remark=request.POST.get('remark', ''),
                
                # ፎቶዎች እና ሰነዶች
                full_length_photo=request.FILES.get('full_length_photo'),
                passport_size_photo=request.FILES.get('passport_size_photo'),
                passport_copy_photo=request.FILES.get('passport_copy_photo')
            )
            applicant.save()
            return JsonResponse({'status': 'success', 'message': 'በተሳካ ሁኔታ ተመዝግቧል!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'የተሳሳተ ጥያቄ'}, status=400)

def get_applicants(request):
    """ለአስተዳዳሪው (Admin) የአመልካቾችን ዝርዝር የሚያሳይ"""
    applicants = Applicant.objects.all().order_by('-applied_at')
    data = []
    for app in applicants:
        data.append({
            'id': app.id,
            'full_name': app.full_name,
            'passport_no': app.passport_no,
            'destination_country': app.destination_country,
            'religion': app.religion,
            'status': app.status,
            'applied_at': app.applied_at.strftime('%Y-%m-%d'),
            
            # የእያንዳንዱ ምስል ሊንክ
            'full_length_photo': app.full_length_photo.url if app.full_length_photo else '',
            'passport_size_photo': app.passport_size_photo.url if app.passport_size_photo else '',
            'passport_copy_photo': app.passport_copy_photo.url if app.passport_copy_photo else '',
            
            # ሌሎቹ መረጃዎች ለሲቪው ህትመት እንዲመቹ
            'post_required': app.post_required,
            'monthly_salary': app.monthly_salary,
            'contract_period': app.contract_period,
            'nationality': app.nationality,
            'date_of_issue': str(app.date_of_issue) if app.date_of_issue else '',
            'date_of_expiry': str(app.date_of_expiry) if app.date_of_expiry else '',
            'phone_number': app.phone_number,
            'place_of_birth': app.place_of_birth,
            'date_of_birth': str(app.date_of_birth) if app.date_of_birth else '',
            'age': app.age,
            'height': app.height,
            'weight': app.weight,
            'complexion': app.complexion,
            'marital_status': app.marital_status,
            'no_of_children': app.no_of_children,
            'education_qualification': app.education_qualification,
            'english_lang': app.english_lang,
            'arabic_lang': app.arabic_lang,
            'previous_employment': app.previous_employment,
            'ironing': app.ironing,
            'cooking': app.cooking,
            'baby_sitting': app.baby_sitting,
            'washing': app.washing,
            'cleaning': app.cleaning,
            'remark': app.remark
        })
    return JsonResponse({'applicants': data})

@csrf_exempt
def update_status(request, pk):
    """የአመልካቹን የቅጥር ሁኔታ (Status) ለመቀየር"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            applicant = Applicant.objects.get(pk=pk)
            applicant.status = data.get('status')
            applicant.save()
            return JsonResponse({'status': 'success'})
        except Applicant.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'አመልካቹ አልተገኘም'}, status=404)

# Create your views here.
