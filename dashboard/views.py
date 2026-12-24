from django.db.models import Avg, Count
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST, require_http_methods
from .classifier import classify
from .forms import DemoForm
from .models import DemoCase

@require_http_methods(['GET','POST'])
def overview(request):
    form = DemoForm(request.POST if request.method == 'POST' else None)
    result = None
    if request.method == 'POST' and form.is_valid():
        signals = [form.cleaned_data[f'signal_{c}'] for c in 'abc']
        try:
            score, label = classify(signals)
        except ValueError as exc:
            form.add_error(None, str(exc))
        else:
            result = DemoCase.objects.create(signal_a=signals[0], signal_b=signals[1], signal_c=signals[2], score=score, label=label)
    summary = DemoCase.objects.aggregate(total=Count('id'), mean=Avg('score'))
    return render(request, 'dashboard/overview.html', {
        'form': form, 'result': result, 'cases': DemoCase.objects.all()[:12],
        'summary': summary, 'pattern_b': DemoCase.objects.filter(label='Pattern B').count(),
    })

@require_POST
def reset(request):
    DemoCase.objects.all().delete()
    return redirect('overview')
