from django.core.exceptions import ObjectDoesNotExist
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.game.requests.game_session_request import SessionActionRequest, StartSessionRequest
from apps.game.serializers import GameSessionSerializer
from apps.game.services.game_session_service import start_session, update_session_action
from apps.game.services.score_service import reset_game_state


class StartSessionView(APIView):
    def post(self, request):
        try:
            payload = StartSessionRequest.from_payload(request.data)
            session = start_session(payload.player_name)
            return Response(GameSessionSerializer(session).data, status=status.HTTP_201_CREATED)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)


class SessionActionView(APIView):
    action_name = ""

    def post(self, request):
        try:
            payload_data = dict(request.data)
            payload_data["action"] = self.action_name or payload_data.get("action", "")
            payload = SessionActionRequest.from_payload(payload_data)
            session = update_session_action(payload.session_id, self.action_name or payload.action)
            return Response(GameSessionSerializer(session).data, status=status.HTTP_200_OK)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"detail": "session not found"}, status=status.HTTP_404_NOT_FOUND)


class PauseSessionView(SessionActionView):
    action_name = "pause"


class ResumeSessionView(SessionActionView):
    action_name = "resume"


class RestartSessionView(SessionActionView):
    action_name = "restart"


class EndSessionView(SessionActionView):
    action_name = "end"


class ResetStateView(APIView):
    def post(self, request):
        session_id = str(request.data.get("session_id", "")).strip()
        if not session_id:
            return Response({"detail": "session_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            reset_game_state(session_id)
            session = update_session_action(session_id, "reset")
            return Response(GameSessionSerializer(session).data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"detail": "session not found"}, status=status.HTTP_404_NOT_FOUND)
