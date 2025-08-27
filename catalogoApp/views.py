from django.shortcuts import render

# Create your views here.
def miTienda(request):
    return render(request, 'catalogoApp/miTienda.html')

def electronica(request):
    data = {
        'categoria' : 'Electronica',
        'productos': [
            {
                'id':1,
                'nombre' : 'Smartphone',
                'descripcion': 'Saca fotos',
                'precio': '$1000'
            },
                        {
                'id':1,
                'nombre' : 'Smartphone',
                'descripcion': 'Saca fotos',
                'precio': '$1000'
            },
        ]
    }
    return render(request, 'catalogoApp/productos.html',data)