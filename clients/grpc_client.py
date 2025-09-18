import grpc
from services import scoring_pb2, scoring_pb2_grpc

def score_prompt_via_grpc(prompt_text: str):
    # Connect to gRPC server
    channel = grpc.insecure_channel('localhost:50051')
    stub = scoring_pb2_grpc.ScoringServiceStub(channel)

    # Create request
    request = scoring_pb2.PromptRequest(prompt=prompt_text)
    
    # Get response
    response = stub.ScorePrompt(request)
    
    return {
        "prompt": response.prompt,
        "risk": response.risk,
        "explanation": response.explanation,
        "source": response.source
    }
