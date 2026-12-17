from django.shortcuts import render, Http404

def reports_list(request):
    """
    Renders the static Reports listing page.
    """
    return render(request, "website/reports/list.html")

def report_detail(request, slug="indian-digital-marketing-agencies-ai-report-2026"):
    """
    Renders the static Report detail page.
    """
    # Accept standard slug or default
    return render(request, "website/reports/detail.html", {"slug": slug})
