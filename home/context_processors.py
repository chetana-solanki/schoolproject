def custom_auth(request):
    '''
    Custom context processor to add authentication-related context variables
    to all templates.
    '''
    return {
        'user_authenticated': request.session.get('is_authenticated', False),
        'user_name': request.session.get('user_name', ''),
        'user_type': request.session.get('user_type', ''),
        'user_id': request.session.get('user_id', ''),
    }