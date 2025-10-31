import json
from django.shortcuts import render

DATA_PATH = r'D:\PROJECTS\WEB_CODING_SESSIONS\Backend\Projects\FakeIdentities\identity\database.json'

def get_identity(id=None) -> list[dict] | dict:
    try:
        with open(DATA_PATH, 'r', encoding='utf-8') as ids:
            all_ids = json.load(ids)
            if id:
                identity = [ident for ident in all_ids if ident.get('id') == id]
                return identity[0]
            return all_ids
    except Exception as e:
        print("Error during data loading...", e)
        return []



def homepage(request):
    return render(request, 'identity/index.html')


def all_identities(request):
    identities = get_identity()

    return render(request, 'identity/all_identities.html', {
        'all_identities': identities
    })


def single_identity(request, id):
    identity = get_identity(id)
    return render(request, 'identity/single_identity.html', {
        'id_info': identity
    })
