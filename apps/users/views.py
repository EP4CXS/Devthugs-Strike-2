from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .requests.profile_request import ProfileRequest
from .serializers import PlayerProfileSerializer
from .services.profile_service import upsert_profile


class ProfileView(APIView):
    def post(self, request):
        try:
            payload = ProfileRequest.from_payload(request.data)
            profile = upsert_profile(payload.display_name)
            return Response(PlayerProfileSerializer(profile).data, status=status.HTTP_201_CREATED)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
