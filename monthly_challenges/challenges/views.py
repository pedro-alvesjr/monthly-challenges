from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render

def months(request, month):
    challenges_text = None
    if month == 'january':
        challenges_text = 'Read the Bible every day.'
    elif month == 'february':
        challenges_text = 'Show love to someone new each week.'
    elif month == 'march':
        challenges_text = 'Spend 10 minutes in prayer every morning.'
    elif month == 'april':
        challenges_text = 'Write down one thing you are grateful for daily.'
    elif month == 'may':
        challenges_text = 'Encourage a friend with a kind message each week.'
    elif month == 'june':
        challenges_text = 'Serve someone in your community once a week.'
    elif month == 'july':
        challenges_text = 'Read a chapter of Proverbs each day.'
    elif month == 'august':
        challenges_text = 'Fast from social media one day a week.'
    elif month == 'september':
        challenges_text = 'Memorize one Bible verse each week.'
    elif month == 'october':
        challenges_text = 'Pray for a different person every day.'
    elif month == 'november':
        challenges_text = 'Thank someone who has helped you each week.'
    elif month == 'december':
        challenges_text = 'Give generously to someone in need.'
    else:
        return HttpResponseNotFound('Choose a valid month.')
    return HttpResponse(challenges_text)