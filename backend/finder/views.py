import os, requests, json
from django.conf import settings
from django.shortcuts import get_object_or_404
from django.http import JsonResponse, HttpResponse
from rest_framework.decorators import api_view
from .models import Business, Verification
from .serializers import BusinessSerializer, VerificationSerializer
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse

# Simple endpoint to search Google Places (placeholder - requires API key)
@api_view(['GET'])
def google_search(request):
    q = request.GET.get('q')
    if not q:
        return JsonResponse({'error':'q required'}, status=400)
    key = settings.GOOGLE_MAPS_API_KEY
    url = f'https://maps.googleapis.com/maps/api/place/textsearch/json?query={q}&key={key}'
    r = requests.get(url)
    data = r.json() if r.status_code==200 else {}
    # return top 10 simplified
    items = []
    for res in data.get('results',[])[:10]:
        items.append({'name':res.get('name'),'address':res.get('formatted_address'),'lat':res.get('geometry',{}).get('location',{}).get('lat'),'lng':res.get('geometry',{}).get('location',{}).get('lng'),'place_id':res.get('place_id')})
    return JsonResponse(items, safe=False)

@api_view(['GET'])
def list_businesses(request):
    qs = Business.objects.all().order_by('-created_at')[:500]
    return JsonResponse(BusinessSerializer(qs, many=True).data, safe=False)

@api_view(['POST'])
def add_business(request):
    data = request.data
    b = Business.objects.create(name=data.get('name'), address=data.get('address',''), city=data.get('city',''), phone=data.get('phone',''), website=data.get('website',''), has_website=bool(data.get('website')), lat=data.get('lat'), lng=data.get('lng'), source=data.get('source','manual'))
    return JsonResponse(BusinessSerializer(b).data)

@api_view(['POST'])
def start_call_verification(request):
    '''Initiate a Twilio outbound call to verify business phone.'''
    business_id = request.data.get('business_id')
    b = get_object_or_404(Business, id=business_id)
    client = None
    try:
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    except Exception:
        return JsonResponse({'error':'twilio not configured'}, status=500)
    to_number = b.phone
    if not to_number:
        return JsonResponse({'error':'no phone number'}, status=400)
    # create Verification record
    v = Verification.objects.create(business=b, method='call', status='initiated')
    # create outgoing call - Twilio will request /api/twilio/voice/ as webhook for call instructions
    try:
        call = client.calls.create(to=to_number, from_=settings.TWILIO_PHONE_NUMBER, url=f"{settings.PUBLIC_BASE_URL}/api/twilio/voice/?verification_id={v.id}")
        v.details = f'call_sid:{call.sid}'
        v.save()
        return JsonResponse({'status':'started','verification_id': v.id})
    except Exception as e:
        v.status = 'failed'; v.details = str(e); v.save()
        return JsonResponse({'error':'call failed','details':str(e)}, status=500)

# Twilio voice webhook for the outbound call - plays message and records response
@api_view(['POST','GET'])
def twilio_voice_webhook(request):
    verification_id = request.GET.get('verification_id') or request.POST.get('verification_id')
    resp = VoiceResponse()
    resp.say('Hello. This is an automated verification call from Local Web Finder. If you are the business owner, please press 1 to confirm your details, or stay on the line to record a short message.')
    resp.record(maxLength=30, action=f"/api/twilio/recording/?verification_id={verification_id}")
    resp.say('Thank you. Goodbye.')
    return HttpResponse(str(resp), content_type='text/xml')

@api_view(['POST','GET'])
def twilio_recording(request):
    verification_id = request.GET.get('verification_id') or request.POST.get('verification_id')
    recording_url = request.POST.get('RecordingUrl') or request.GET.get('RecordingUrl')
    transcription_text = request.POST.get('TranscriptionText','')
    try:
        v = Verification.objects.get(id=verification_id)
        v.status = 'recorded'
        v.details = (v.details or '') + '\nRecording: ' + (recording_url or '') + '\nTranscription:' + (transcription_text or '')
        v.save()
        # naive set business verified if recorded
        v.business.verified = True
        v.business.verification_notes = (v.business.verification_notes or '') + '\nVerified by call.'
        v.business.save()
    except Exception:
        pass
    return JsonResponse({'status':'ok'})

# OSINT check placeholder - in production use social APIs, scraping, or OpenAI to analyze mentions
@api_view(['POST'])
def osint_check(request):
    data = request.data
    business_name = data.get('name')
    # placeholder: call OpenAI or scrape public profiles; here we just return dummy signals
    signals = {'mentions_found': 0, 'social_profiles': [], 'likely_owner_email': None, 'confidence': 0.2}
    return JsonResponse(signals)

