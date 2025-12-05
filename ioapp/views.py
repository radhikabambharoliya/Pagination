from django.shortcuts import render
from django.core.paginator import Paginator

def index(request):
    result = None

    # Read num from POST OR GET
    if request.method == "POST":
        num = request.POST.get("number_input")
    else:
        num = request.GET.get("num")  # for pagination

    data_list = []

    # If num exists, build data_list
    if num:
        try:
            num = int(num)
            result = num * 2  # your output logic
            data_list = ["Item " + str(i) for i in range(1, num + 1)]
        except:
            result = "Invalid number!"
            data_list = []

    # Pagination
    paginator = Paginator(data_list, 10)
    page_number = request.GET.get("page")
    ServiceDatafinal = paginator.get_page(page_number)

    return render(request, "index.html", {
        "result": result,
        "ServiceDatafinal": ServiceDatafinal,
        "num": num
    })
