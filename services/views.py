import json
import traceback
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import ConciergeRequest


def _clean_str(value, default=''):
    return value.strip() if isinstance(value, str) else default


def home(request):
    return render(request, 'services/index.html')


def canary(request):
    """Temporary diagnostic route (no DB query) to expose the exact render traceback."""
    try:
        return render(request, 'services/index.html')
    except Exception:
        return HttpResponse(
            f'<pre>{traceback.format_exc()}</pre>',
            status=500,
            content_type='text/html; charset=utf-8',
        )


@require_POST
def submit_inquiry(request):
    if request.content_type and 'application/json' in request.content_type:
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'ok': False, 'error': 'Invalid JSON payload.'}, status=400)
        if not isinstance(data, dict):
            return JsonResponse({'ok': False, 'error': 'JSON body must be an object.'}, status=400)
    else:
        data = request.POST

    full_name = _clean_str(data.get('full_name') or data.get('name'))
    whatsapp_phone = _clean_str(data.get('whatsapp_phone') or data.get('phone'))

    if not full_name or not whatsapp_phone:
        return JsonResponse(
            {'ok': False, 'error': 'Full name and WhatsApp/Phone are required.'},
            status=400,
        )

    pillar = data.get('pillar')
    currency = data.get('currency')

    inquiry = ConciergeRequest.objects.create(
        full_name=full_name,
        email=_clean_str(data.get('email')),
        whatsapp_phone=whatsapp_phone,
        country=_clean_str(data.get('country')),
        pillar=pillar if pillar in ('surprise', 'errand') else 'surprise',
        package_name=_clean_str(data.get('package_name') or data.get('package'), 'Custom Request'),
        currency=currency if currency in ('USD', 'ETB') else 'USD',
        estimated_budget=_clean_str(data.get('estimated_budget') or data.get('budget')),
        target_location=_clean_str(data.get('target_location') or data.get('location'), 'Addis Ababa'),
        details=_clean_str(data.get('details') or data.get('message')),
    )

    return JsonResponse(
        {
            'ok': True,
            'id': inquiry.id,
            'status': inquiry.get_status_display(),
            'message': 'Request saved! Ethio Diaspora will contact you on WhatsApp shortly.',
        },
        status=201,
    )