from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.template.loader import render_to_string

challenges_list = {
    'january': 'Read the Bible every day.',
    'february': 'Show love to someone new each week.',
    'march': 'Spend 10 minutes in prayer every morning.',
    'april': 'Write down one thing you are grateful for daily.',
    'may': 'Encourage a friend with a kind message each week.',
    'june': 'Serve someone in your community once a week.',
    'july': 'Read a chapter of Proverbs each day.',
    'august': 'Fast from social media one day a week.',
    'september': 'Memorize one Bible verse each week.',
    'october': 'Pray for a different person every day.',
    'november': 'Thank someone who has helped you each week.',
    'december': 'Give generously to someone in need.',
}

def index(request):
    list_items = ''
    months = list(challenges_list.keys())

    for month in months:
        capitalized_month = month.capitalize()
        redirect_month = reverse('month-challenge', args=[month])
        list_items += f'<li><a href="{redirect_month}">{capitalized_month}</a></li>'

    response_data = f'<ul>{list_items}</ul>'
    return HttpResponse(response_data)

def challenges_by_number(request, month):
    challenges = list(challenges_list.keys())

    if month > len(challenges):
        return HttpResponseNotFound('Enter a valid month.')

    redirect_month = challenges[month - 1]
    redirect_path = reverse('month-challenge', args=[redirect_month])
    return HttpResponseRedirect(redirect_path)

def challenges(request, month):
    try:
        challenges_text = challenges_list[month]
        challenges_response = render_to_string('challenges/challenge.html')
    except:
        return HttpResponseNotFound('<h1>Enter a valid month.</h1>')
    return HttpResponse(challenges_response)

