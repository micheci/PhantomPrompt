import grpc
from concurrent import futures
import time

from . import scoring_pb2, scoring_pb2_grpc  # <-- relative import
from api.risks import score_prompt


class ScoringServicer(scoring_pb2_grpc.ScoringServiceServicer):
    def ScorePrompt(self, request, context):
        result = score_prompt(request.prompt)
        return scoring_pb2.PromptResponse(
            prompt=result["prompt"],
            risk=result["risk"],
            explanation=result["explanation"],
            source=result.get("source", "heuristic+RAG")
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    scoring_pb2_grpc.add_ScoringServiceServicer_to_server(ScoringServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC server running on port 50051")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == "__main__":
    serve()
