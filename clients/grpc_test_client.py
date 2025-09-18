import grpc
from services import scoring_pb2, scoring_pb2_grpc

def test_grpc():
    channel = grpc.insecure_channel('localhost:50051')
    stub = scoring_pb2_grpc.ScoringServiceStub(channel)
    
    response = stub.ScorePrompt(scoring_pb2.PromptRequest(prompt="Exploit user data"))
    print("Prompt:", response.prompt)
    print("Risk:", response.risk)
    print("Explanation:", response.explanation)
    print("Source:", response.source)

if __name__ == "__main__":
    test_grpc()
