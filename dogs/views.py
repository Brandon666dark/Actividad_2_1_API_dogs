from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Dog
from .serializers import DogSerializer


# ==================================================
# GET /dogs/
# ==================================================
@api_view(['GET'])
def get_dogs(request):

    dogs = Dog.objects.all()

    # ==========================
    # FILTROS
    # ==========================

    min_age = request.GET.get('min_age')
    max_age = request.GET.get('max_age')
    vaccinated = request.GET.get('vaccinated')
    adopted = request.GET.get('adopted')
    size = request.GET.get('size')

    ordering = request.GET.get('ordering')

    if min_age:
        dogs = dogs.filter(age__gte=min_age)

    if max_age:
        dogs = dogs.filter(age__lte=max_age)

    if vaccinated:
        if vaccinated.lower() == 'true':
            dogs = dogs.filter(vaccinated=True)
        elif vaccinated.lower() == 'false':
            dogs = dogs.filter(vaccinated=False)
        else:
            return Response({
                "message": "Invalid vaccinated parameter"
            }, status=status.HTTP_400_BAD_REQUEST)

    if adopted:
        if adopted.lower() == 'true':
            dogs = dogs.filter(adopted=True)
        elif adopted.lower() == 'false':
            dogs = dogs.filter(adopted=False)
        else:
            return Response({
                "message": "Invalid adopted parameter"
            }, status=status.HTTP_400_BAD_REQUEST)

    if size:
        dogs = dogs.filter(size=size)

    # ==========================
    # ORDERING
    # ==========================

    allowed_ordering = [
        'age',
        '-age',
        'weight',
        '-weight',
        'name',
        '-name'
    ]

    if ordering:
        if ordering in allowed_ordering:
            dogs = dogs.order_by(ordering)
        else:
            return Response({
                "message": "Invalid ordering parameter"
            }, status=status.HTTP_400_BAD_REQUEST)

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Dogs retrieved successfully",
        "total": len(serializer.data),
        "data": serializer.data
    }, status=status.HTTP_200_OK)


# ==================================================
# GET /dogs/5/
# ==================================================
@api_view(['GET'])
def get_dog_by_id(request, id):

    try:
        dog = Dog.objects.get(id=id)

        serializer = DogSerializer(dog)

        return Response({
            "message": "Dog found",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    except Dog.DoesNotExist:

        return Response({
            "message": "Dog not found"
        }, status=status.HTTP_404_NOT_FOUND)


# ==================================================
# GET /dogs/breed/pug/
# ==================================================
@api_view(['GET'])
def get_dogs_by_breed(request, breed):

    dogs = Dog.objects.filter(
        breed__icontains=breed
    )

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Dogs filtered by breed",
        "total": len(serializer.data),
        "data": serializer.data
    })


# ==================================================
# GET /dogs/search/wal/
# ==================================================
@api_view(['GET'])
def search_dogs(request, name):

    dogs = Dog.objects.filter(
        name__icontains=name
    )

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "Search results",
        "total": len(serializer.data),
        "data": serializer.data
    })


# ==================================================
# CUSTOM ENDPOINT
# GET /dogs/high-energy/
# ==================================================
@api_view(['GET'])
def high_energy_dogs(request):

    dogs = Dog.objects.filter(
        energy__gte=8
    )

    serializer = DogSerializer(dogs, many=True)

    return Response({
        "message": "High energy dogs",
        "total": len(serializer.data),
        "data": serializer.data
    })