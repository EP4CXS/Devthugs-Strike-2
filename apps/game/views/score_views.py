from django.core.exceptions import ObjectDoesNotExist
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.game.requests.score_request import ScoreRequest
from apps.game.serializers import ScoreRecordSerializer
from apps.game.services.score_service import get_highest_score, get_recent_scores, save_score


class SaveScoreView(APIView):
    def post(self, request):
        try:
            payload = ScoreRequest.from_payload(request.data)
            score_record = save_score(
                session_id=payload.session_id,
                player_name=payload.player_name,
                score=payload.score,
                timer_value=payload.timer_value,
                game_status=payload.game_status,
            )
            return Response(ScoreRecordSerializer(score_record).data, status=status.HTTP_201_CREATED)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"detail": "session not found"}, status=status.HTTP_404_NOT_FOUND)


class HighestScoreView(APIView):
    def get(self, request):
        return Response({"high_score": get_highest_score()}, status=status.HTTP_200_OK)


class RecentScoresView(APIView):
    def get(self, request):
        rows = get_recent_scores(limit=10)
        return Response(ScoreRecordSerializer(rows, many=True).data, status=status.HTTP_200_OK)
