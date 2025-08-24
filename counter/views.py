from django.shortcuts import render
import requests

API_KEY = 'YUNIWGtFiYbT82tiooQ/Hw==04isCXXNkZujSxa3'


def home(request):
    api = None
    off_api = None  # Open Food Facts result

    if request.method == 'POST':
        query = request.POST.get('query', '')

        # --- api-ninjas ---
        api_url = f'https://api.api-ninjas.com/v1/nutrition?query={query}'
        try:
            response = requests.get(api_url, headers={'X-Api-Key': API_KEY})
            response.raise_for_status()  # raises error if status != 200
            api = response.json()
        except requests.exceptions.RequestException as e:
            api = {"error": "Oops! There was an error fetching data."}
            print(e)

        # --- Open Food Facts ---
        off_url = f"https://world.openfoodfacts.org/api/v2/search?fields=product_name,nutriments&page_size=10&search_terms={query}"
        try:
            off_response = requests.get(off_url)
            off_response.raise_for_status()
            off_api = off_response.json()
        except requests.exceptions.RequestException as e:
            off_api = {
                "error": "Oops! There was an error fetching Open Food Facts data."}
            print(e)

    return render(request, 'home.html', {'api': api, 'off_api': off_api})
