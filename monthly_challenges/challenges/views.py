from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render

challenges = {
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

def months(request, month):
    try:
        challenges_text = challenges[month]
    except:
        return HttpResponseNotFound
    return HttpResponse(challenges_text)