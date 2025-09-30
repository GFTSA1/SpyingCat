from rest_framework import generics, mixins, status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

import requests
from cats.models import Cat, Mission, Target
from cats.serializers import CatSerializer, MissionSerializer, TargetSerializer


class ListCreateCatsView(
    generics.GenericAPIView, mixins.ListModelMixin, mixins.CreateModelMixin
):
    queryset = Cat.objects.all()
    serializer_class = CatSerializer

    def get(self, requset, *args, **kwargs):
        return self.list(requset, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        breeds_json = requests.get("https://api.thecatapi.com/v1/breeds").json()
        breed_names = {breed["name"].lower() for breed in breeds_json}
        breed_for_validation = request.data.get("breed")

        if breed_for_validation.lower() in breed_names:
            return super().create(request, *args, **kwargs)
        else:
            return Response(
                {
                    "error": f"The breed '{request.data.get('breed')}' is not a valid breed."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )


class RetrieveUpdateDestroyCatView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cat.objects.all()
    serializer_class = CatSerializer

    def patch(self, request, pk=None, *args, **kwargs):
        if request.data.get("salary") is not None and request.data.get("salary") < 0:
            return Response(
                {"error": "Salary is expected to be greater than 0."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if (
            request.data.get("breed") is not None
            or request.data.get("name") is not None
            or request.data.get("experience") is not None
        ):
            return Response(
                {"error": "You can only update the salary field"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return self.partial_update(request, pk, *args, **kwargs)


class MissionView(
    generics.GenericAPIView, mixins.ListModelMixin, mixins.CreateModelMixin
):
    queryset = Mission.objects.all()
    serializer_class = MissionSerializer

    def post(self, requset, *args, **kwargs):
        return self.create(requset, *args, **kwargs)


class UpdateDestroyMission(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mission.objects.all()
    serializer_class = MissionSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.cat is not None:
            return Response(
                data={"Mission after assigning to a cat is not deletable"},
                status=400,
            )
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class TargetUpdateView(generics.UpdateAPIView):
    queryset = Target.objects.all()
    serializer_class = TargetSerializer
