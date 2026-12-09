from core.models import Category,New
from core.utils import valyutalar
def main(request):

    if request.path.startswith('/admin'):
        return {}

    categories = Category.objects.filter(is_menu=True)

    ctx = {
        'svejiy':New.objects.all().order_by('-id')[:8],
        'categories': categories,
        'valyuta': valyutalar(['rub', 'eur', 'usd'])

    }
    return ctx


















