from django.db import models

class Applicant(models.Model):
    # --- APPLICATION DETAIL / የቅጥር መረጃ ---
    post_required = models.CharField(max_length=100, default="HOUSE MAID", verbose_name="የሚፈለገው የስራ መደብ")
    monthly_salary = models.CharField(max_length=50, blank=True, null=True, verbose_name="ወርሃዊ ደሞዝ")
    contract_period = models.CharField(max_length=50, default="2 Years", verbose_name="የውል ዘመን")
    destination_country = models.CharField(max_length=100, default="SAUDI", verbose_name="የሚሄድበት ሀገር")
    
    # --- DETAILS OF APPLICANT / የአመልካች ዝርዝር ---
    full_name = models.CharField(max_length=255, verbose_name="ሙሉ ስም")
    nationality = models.CharField(max_length=100, default="ETHIOPIA", verbose_name="ዜግነት")
    passport_no = models.CharField(max_length=50, unique=True, verbose_name="የፓስፖርት ቁጥር")
    date_of_issue = models.DateField(blank=True, null=True, verbose_name="የተሰጠበት ቀን")
    date_of_expiry = models.DateField(blank=True, null=True, verbose_name="የሚያበቃበት ቀን")
    phone_number = models.CharField(max_length=20, verbose_name="ስልክ ቁጥር")
    email = models.EmailField(blank=True, null=True, verbose_name="ኢሜል")
    
    # --- GENERAL DETAIL / አጠቃላይ መግለጫ ---
    religion = models.CharField(max_length=50, blank=True, null=True, verbose_name="ሃይማኖት")
    place_of_birth = models.CharField(max_length=150, blank=True, null=True, verbose_name="የትውልድ ቦታ")
    date_of_birth = models.DateField(blank=True, null=True, verbose_name="የትውልድ ቀን")
    age = models.IntegerField(blank=True, null=True, verbose_name="ዕድሜ")
    height = models.CharField(max_length=50, blank=True, null=True, verbose_name="ቁመት")
    weight = models.CharField(max_length=50, blank=True, null=True, verbose_name="ክብደት")
    complexion = models.CharField(max_length=100, blank=True, null=True, verbose_name="የቆዳ ቀለም")
    marital_status = models.CharField(max_length=50, blank=True, null=True, verbose_name="የጋብቻ ሁኔታ")
    no_of_children = models.CharField(max_length=50, blank=True, null=True, verbose_name="የልጆች ብዛት")
    education_qualification = models.CharField(max_length=100, default="PRIMARY LEVEL", verbose_name="የትምህርት ደረጃ")
    
    # --- LANGUAGE AND EDUCATION / ቋንቋ ---
    english_lang = models.CharField(max_length=10, default="NO", verbose_name="እንግሊዘኛ")
    arabic_lang = models.CharField(max_length=10, default="NO", verbose_name="አረብኛ")
    
    # --- PREVIOUS EMPLOYMENT ABROAD / የውጭ ሀገር የስራ ልምድ ---
    previous_employment = models.TextField(blank=True, null=True, verbose_name="የቀድሞ ስራ ልምድ")
    
    # --- SKILL & EXPERIENCE / ክህሎቶች (YES/NO) ---
    ironing = models.CharField(max_length=10, default="YES", verbose_name="ልብስ መተኮስ")
    cooking = models.CharField(max_length=10, default="NO", verbose_name="ምግብ ማብሰል")
    baby_sitting = models.CharField(max_length=10, default="YES", verbose_name="ህጻናት መንከባከብ")
    washing = models.CharField(max_length=10, default="YES", verbose_name="ልብስ ማጠብ")
    cleaning = models.CharField(max_length=10, default="YES", verbose_name="ቤት ማጽዳት")
    remark = models.TextField(blank=True, null=True, verbose_name="ማሳሰቢያ/ሬማርክ")
    
    # --- PHOTOS AND DOCUMENTS / ፎቶዎች እና ሰነዶች ---
    full_length_photo = models.ImageField(upload_to='applicants/full_photos/', verbose_name="የቁም ፎቶ")
    passport_size_photo = models.ImageField(upload_to='applicants/passport_photos/', verbose_name="የጉርድ ፎቶ")
    passport_copy_photo = models.ImageField(upload_to='applicants/passport_copies/', verbose_name="የፓስፖርት ኮፒ")
    
    # --- STATUS / የሂደት ሁኔታ ---
    STATUS_CHOICES = [
        ('PENDING', 'Pending (በመጠባበቅ ላይ)'),
        ('APPROVED', 'Approved (የጸደቀ)'),
        ('DEPLOYED', 'Deployed (የሄደ/የተቀጠረ)'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="የቅጥር ሁኔታ")
    applied_at = models.DateTimeField(auto_now_add=True, verbose_name="የተመዘገበበት ቀን")

    def __str__(self):
        return f"{self.full_name} - {self.passport_no}"

# Create your models here.
