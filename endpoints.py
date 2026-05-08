    
URL = 'https://stellarburgers.education-services.ru'

class Endpoints:
    POST_CREATE_USER = f'{URL}/api/auth/register'
    POST_LOGIN_USER = f'{URL}/api/auth/login'
    POST_CREATE_ORDER = f'{URL}/api/orders'
    DELETE_USER = f'{URL}/api/auth/user'

