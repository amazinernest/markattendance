from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from attendance_platform.apps.courses.models import Course
from attendance_platform.apps.academics.models import AcademicSession, Semester
from attendance_platform.apps.attendance.models import AttendanceSession

def home(request):
    if request.user.is_authenticated:
        return redirect('frontend:dashboard')
    return render(request, 'frontend/landing.html')

def features(request):
    return render(request, 'frontend/features.html')

def how_it_works(request):
    return render(request, 'frontend/how_it_works.html')

def exam_compliance(request):
    return render(request, 'frontend/exam_compliance.html')

def pricing(request):
    return render(request, 'frontend/pricing.html')

def privacy_policy(request):
    return render(request, 'frontend/privacy.html')

def terms_and_conditions(request):
    return render(request, 'frontend/terms.html')

@login_required
def dashboard(request):
    user = request.user
    if hasattr(user, 'role') and user.role == user.Role.LECTURER:
        courses = Course.objects.filter(lecturer=user)
    else:
        courses = Course.objects.all()

    current_session = AcademicSession.objects.order_by('-start_date').first()
    current_semester = Semester.objects.filter(session=current_session).first() if current_session else None

    total_courses = courses.count()
    total_students = sum(c.expected_population for c in courses)

    # Calculate actual average attendance rate across active courses' sessions + per-course stats
    rates = []
    course_cards = []
    for c in courses:
        pop = c.enrolled_count or c.expected_population
        c_rates = []
        sessions = c.attendance_sessions.all()
        for sess in sessions:
            if pop > 0:
                r = min((sess.records.count() / pop) * 100.0, 100.0)
                rates.append(r)
                c_rates.append(r)
        course_cards.append({
            'course': c,
            'sessions_count': sessions.count(),
            'latest_session': sessions.first(),
            'avg_turnout': round(sum(c_rates) / len(c_rates), 1) if c_rates else 0.0,
        })
    avg_attendance = round(sum(rates) / len(rates), 1) if rates else 0.0

    active_sessions = AttendanceSession.objects.filter(course__in=courses, is_active=True).select_related('course')

    context = {
        'courses': courses,
        'course_cards': course_cards,
        'active_sessions': active_sessions,
        'current_session': current_session,
        'current_semester': current_semester,
        'total_courses': total_courses,
        'total_students': total_students,
        'avg_attendance': avg_attendance,
    }
    return render(request, 'frontend/dashboard.html', context)
